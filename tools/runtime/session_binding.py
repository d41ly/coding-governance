#!/usr/bin/env python3
"""session_binding.py — the session binding, I17: one record per session on every source (TOOL-dWellOiledMachine-12).

THE RECORD is `<git-common-dir>/gov/session-bindings/<session id>.md`, node-local and never committed: a
header of `key: value` lines in FIELDS' order (`session`, `owner` `yes`, `machine` or the act id, `build` a slug or
`none`, `act` an act id or `none`, `node` the fleet tag, `started-utc`, `after` a session id or `none`,
`source`, `transcript`, `bound-utc`), then any `## <name>` sections, then, where the session holds an
orientation card, the line `<!-- card -->` and the card's bytes after it, unchanged (TOOL-dWellOiledMachine-38
S1): the CARD VIEW is every byte after that line, and a record with no such line has none. A write that names
no section keeps each section's bytes as they were and the card view as it was; the header is re-rendered.
The session id is refused unless it matches SID_RE and carries no `..`, the card's rule, so a refused id is
never joined into a path.

THE ONE WRITER. Every write holds `<sid>.lock` beside the record through `locks.hold_lock` and replaces the
record by a rename in its own directory, so two writers of one record, each its own process, never lose
each other's write.

    python session_binding.py bind                       the SessionStart hook: the payload JSON on stdin
    python session_binding.py set <sid> <key> <value>    one header field, held to its grammar
    python session_binding.py put-section <sid> <name>   the section's body on stdin, replacing the section
    python session_binding.py put-card <sid>             the card view from stdin, replacing it
    python session_binding.py path <sid>                 the record's path
    python session_binding.py read <sid>                 the record; exit 2 where there is none
    python session_binding.py read <sid> --card          the card view; exit 2 where there is none

`read <sid> --card` reads, where the record holds no card view, the retired per-session card
`<git-common-dir>/orientation/<sid>.md` as an upgrade step (S5), naming it `(legacy card)` on stderr; nothing
here writes that file.
    python session_binding.py misses [--since <utc>]     one `card miss —` line per undelivered replay
    python session_binding.py precompact                 the PreCompact hook: the payload JSON on stdin
    python session_binding.py --fixture [--plant <case>] every case of PLANTS, or one

`bind` reads `session_id`, `source` and `transcript_path`: `started-utc` is written once, `source`,
`transcript` and `bound-utc` on every call; `owner` and `act` read the launch environment's `GOV_ACT`, and
where it is absent `owner` is `machine` when `GOV_SESSION_KIND` is set to any value, the marker every
machine launcher sets, else `yes`; and
on `resume` or `fork` `after` is the first `sessionId` the transcript's first line carries where it differs
from this session's. It prints nothing on stdout, since a SessionStart hook's stdout reaches the session.

`misses` lists each binding whose `source` is `resume`, `compact` or `fork` and whose `owner` is `yes` or
`machine`, a machine-launched session's card replayed as the owner's (TOOL-dWellOiledMachine-90 S31),
when its `## delivery` section holds no `delivered —` line within DELIVERY_WINDOW_S of its `bound-utc`
(`hook never ran`) or holds a `not delivered — <reason>` line (that reason), then `card misses — <n>`.

`precompact` reads `session_id`, `transcript_path`, `trigger` and `cwd`. Where the session's tree holds
changes to tracked files it records `git stash create`'s commit under the local ref
`refs/gov/checkpoints/<sid>/<n>` and appends `checkpoint — <sha12> · <k> path(s) · <utc>` to the
binding's `## checkpoint`, touching neither the tree, the index nor any branch. Then it writes one
`compaction` journal line carrying `session`, `build`, `item` and `trigger` through `journal.write_journal_line`.
The item is the act record's `item` for an act session, else the `next` item the loop kit's
`position.py <slug> --json` names for the binding's build, else `none`.

Exit 0 done, 2 a refusal named on one line (stderr for the two hook verbs, stdout for the rest).

WHAT IT DOES NOT CHECK: that `after` is the session this one resumed, since a harness that writes no
predecessor id leaves `none`; untracked files at a compaction, which `git stash create` does not carry; and
a reader that takes no lock, which may read a record the instant before a writer's rename.
"""
from __future__ import annotations

import contextlib
import datetime
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import journal  # noqa: E402
import launch  # noqa: E402
from locks import hold_lock  # noqa: E402

FIELDS = ("session", "owner", "build", "act", "node", "started-utc", "after", "source", "transcript",
          "bound-utc")
SID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
ACT_RE = re.compile(r"act-[0-9a-f]{12}")
SLUG_RE = re.compile(r"[A-Za-z0-9]+")
WORD_RE = re.compile(r"[a-z][a-z0-9-]*")
TAG_RE = re.compile(r"[A-Za-z0-9._-]+")
UTC_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")
REPLAYED_SOURCES = ("resume", "compact", "fork")
DELIVERY_WINDOW_S = 60
POSITION_BOUND = 30
NONE = "none"
MACHINE = "machine"
SAY = "session-binding"
#: The line after which the record holds the card view (TOOL-dWellOiledMachine-38 S1).
CARD_MARK = "<!-- card -->"
LEGACY_CARD = "(legacy card)"


class Refused(Exception):
    """A refusal by name: nothing was written."""


def render_utc(when=None) -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() if when is None else when))


def parse_utc(text):
    """Epoch seconds of a `YYYY-MM-DDTHH:MM:SSZ` stamp, or None."""
    if not isinstance(text, str) or not UTC_RE.fullmatch(text):
        return None
    return datetime.datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=datetime.timezone.utc).timestamp()


def check_session_id(sid) -> str:
    """`sid` where it may be joined into a path; Refused naming it otherwise (S1, the card's rule)."""
    if not isinstance(sid, str) or not sid:
        raise Refused("no session id: none in the payload and none given")
    if ".." in sid:
        raise Refused(f"session id {sid!r} carries '..' and is not joined into a path")
    if not SID_RE.fullmatch(sid):
        raise Refused(f"session id {sid!r} carries a path separator or a byte outside [A-Za-z0-9._-] and is not "
                      f"joined into a path")
    return sid


def check_one_line(value, key) -> str:
    if not isinstance(value, str) or not value or "\n" in value or "\r" in value or len(value) > 1024:
        raise Refused(f"{key} {str(value)[:60]!r} is not one line of 1 to 1024 characters")
    return value


#: Each settable field's grammar; `session` is the file's own name and is never set.
FIELD_CHECKS = {
    "owner": lambda v: v in ("yes", MACHINE) or bool(ACT_RE.fullmatch(v)),
    "build": lambda v: v == NONE or bool(SLUG_RE.fullmatch(v)),
    "act": lambda v: v == NONE or bool(ACT_RE.fullmatch(v)),
    "node": lambda v: v == NONE or bool(TAG_RE.fullmatch(v)),
    "started-utc": lambda v: bool(UTC_RE.fullmatch(v)),
    "after": lambda v: v == NONE or (bool(SID_RE.fullmatch(v)) and ".." not in v),
    "source": lambda v: v == NONE or bool(WORD_RE.fullmatch(v)),
    "transcript": lambda v: True,
    "bound-utc": lambda v: v == NONE or bool(UTC_RE.fullmatch(v)),
}


def check_field(key, value) -> str:
    if key not in FIELD_CHECKS:
        raise Refused(f"{key!r} is not a settable field: one of {', '.join(FIELD_CHECKS)}")
    check_one_line(value, key)
    if not FIELD_CHECKS[key](value):
        raise Refused(f"{key} {value!r} is outside that field's grammar")
    return value


def resolve_bindings_dir(repo=None) -> pathlib.Path:
    """`<git-common-dir>/gov/session-bindings` of the repository at `repo` (the working directory where None)."""
    p = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=repo,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    common = p.stdout.strip()
    if p.returncode != 0 or not common:
        raise Refused(f"no git repository at {repo or os.getcwd()}, so the binding has no home")
    return pathlib.Path(common) / "gov" / "session-bindings"


def resolve_binding_path(sid, repo=None) -> pathlib.Path:
    return resolve_bindings_dir(repo) / f"{check_session_id(sid)}.md"


def parse_binding(text):
    """(header, sections) of a record's text: the header an ordered dict of its `key: value` lines, each
    section `[name, its lines from the heading on, trailing blank lines cut]`."""
    header, sections, cur = {}, [], None
    for line in text.replace("\r\n", "\n").split("\n"):
        if line.startswith("## "):
            cur = [line[3:].strip(), [line]]
            sections.append(cur)
        elif cur is not None:
            cur[1].append(line)
        elif ": " in line:
            key, _sep, value = line.partition(": ")
            header[key] = value
    for s in sections:
        while len(s[1]) > 1 and not s[1][-1].strip():
            s[1].pop()
    return header, sections


def extract_card(text):
    """(the record above the card marker, the card view or None): one partition, the card's bytes untouched."""
    head, sep, card = text.partition(f"\n{CARD_MARK}\n")
    return (head + "\n", card) if sep else (text, None)


def render_binding(header, sections, card=None) -> str:
    keys = [k for k in FIELDS if k in header] + [k for k in header if k not in FIELDS]
    text = "".join(f"{k}: {header[k]}\n" for k in keys)
    for _name, lines in sections:
        text += "\n" + "\n".join(lines) + "\n"
    return text if card is None else f"{text}{CARD_MARK}\n{card}"


def derive_node_tag(repo=None) -> str:
    """This node's fleet tag: `GOV_NODE` where set, else the tag the repository's fleet answers, else `none`."""
    node = os.environ.get("GOV_NODE", "").strip()
    if TAG_RE.fullmatch(node):
        return node
    try:
        import profile as node_profile  # the kit's own module, which shadows the stdlib's from HERE
        tag = node_profile.resolve_repo_fleet_tag(repo or os.getcwd())
    except Exception:  # noqa: BLE001 — a node tag is a label; no read of it stops a binding
        tag = ""
    return tag if TAG_RE.fullmatch(tag or "") else NONE


def build_header(sid, repo=None) -> dict:
    """A new record's header: every field, `started-utc` now and the rest `none` but owner and node."""
    return {"session": sid, "owner": "yes", "build": NONE, "act": NONE, "node": derive_node_tag(repo),
            "started-utc": render_utc(), "after": NONE, "source": NONE, "transcript": NONE, "bound-utc": NONE}


def write_binding_text(path, text) -> None:
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_bytes(text.encode("utf-8"))
    for _attempt in range(50):   # a reader holding the file open on Windows refuses the replace for a moment
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.02)
    os.replace(tmp, path)


def set_binding(sid, change, repo=None, card=None) -> pathlib.Path:
    """Apply `change(header, sections)` to the record of `sid` under its lock, creating it where absent; the
    card view is kept as it was, or replaced by `card` where one is given."""
    path = resolve_binding_path(sid, repo)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with hold_lock(path.with_name(f"{sid}.lock")):
            try:
                head, held = extract_card(path.read_bytes().decode("utf-8", "replace"))
                header, sections = parse_binding(head)
            except FileNotFoundError:
                header, sections, held = build_header(sid, repo), [], None
            header["session"] = sid
            change(header, sections)
            write_binding_text(path, render_binding(header, sections, held if card is None else card))
    except TimeoutError as exc:
        raise Refused(str(exc)) from None
    return path


def read_binding(sid, repo=None):
    """(header, sections) of the record of `sid`, or None where there is none."""
    held = read_binding_card(sid, repo)
    return None if held is None else held[:2]


def read_binding_card(sid, repo=None):
    """(header, sections, card view or None) of the record of `sid`, or None where there is none."""
    try:
        text = resolve_binding_path(sid, repo).read_bytes().decode("utf-8", "replace")
    except FileNotFoundError:
        return None
    head, card = extract_card(text)
    return (*parse_binding(head), card)


def read_card_view(sid, repo=None):
    """(the card view, `(legacy card)` or ''), the retired `<git-common-dir>/orientation/<sid>.md` read where
    the record holds none (S5); None where neither holds a card."""
    held = read_binding_card(sid, repo)
    if held is not None and held[2] is not None:
        return held[2], ""
    legacy = resolve_bindings_dir(repo).parent.parent / "orientation" / f"{check_session_id(sid)}.md"
    try:
        return legacy.read_bytes().decode("utf-8", "replace"), LEGACY_CARD
    except (FileNotFoundError, IsADirectoryError, PermissionError):
        return None


def read_section(sections, name) -> list:
    """The lines of section `name` below its heading, blank lines dropped; [] where absent."""
    for n, lines in sections:
        if n == name:
            return [ln for ln in lines[1:] if ln.strip()]
    return []


def set_section(sections, name, body_lines) -> None:
    lines = [f"## {name}", *body_lines]
    for s in sections:
        if s[0] == name:
            s[1] = lines
            return
    sections.append([name, lines])


def read_transcript_after(transcript, sid) -> str:
    """The first `sessionId` the transcript's first line carries where it is not `sid`, else `none`."""
    try:
        with open(transcript, "rb") as fh:
            first = json.loads(fh.readline().decode("utf-8", "replace") or "{}")
    except (OSError, ValueError, TypeError):
        return NONE
    prior = first.get("sessionId") if isinstance(first, dict) else None
    if not isinstance(prior, str) or prior == sid or ".." in prior or not SID_RE.fullmatch(prior):
        return NONE
    return prior


def read_payload(raw) -> dict:
    try:
        payload = json.loads(raw.decode("utf-8", "replace") if isinstance(raw, bytes) else raw)
    except ValueError as exc:
        raise Refused(f"the hook payload is not JSON: {exc}") from None
    if not isinstance(payload, dict):
        raise Refused("the hook payload is not a JSON object")
    return payload


def resolve_session_tree(payload) -> str:
    """The session's own tree: the payload's `cwd` where git places it in a repository, else the working dir."""
    cwd = payload.get("cwd")
    if isinstance(cwd, str) and cwd and os.path.isdir(cwd):
        p = subprocess.run(["git", "-C", cwd, "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
        if p.returncode == 0 and p.stdout.strip():
            return p.stdout.strip()
    return os.getcwd()


def run_bind(payload, env=None, repo=None) -> pathlib.Path:
    """S3: the binding of the payload's session, on every source."""
    env = os.environ if env is None else env
    sid = check_session_id(payload.get("session_id"))
    source = payload.get("source")
    source = source if isinstance(source, str) and WORD_RE.fullmatch(source) else NONE
    transcript = payload.get("transcript_path")
    transcript = transcript if isinstance(transcript, str) and transcript and "\n" not in transcript else NONE
    act = env.get("GOV_ACT", "")
    if act and not ACT_RE.fullmatch(act):
        raise Refused(f"GOV_ACT {act[:40]!r} is not an act id, act- and twelve hex digits")
    after = read_transcript_after(transcript, sid) if source in ("resume", "fork") and transcript != NONE else None
    # TOOL-dWellOiledMachine-77: a machine launcher's marker, of any value, empty too, is never the owner.
    owner = act or (MACHINE if "GOV_SESSION_KIND" in env else "yes")

    def set_fields(header, _sections):
        header.update({"owner": owner, "act": act or NONE, "source": source, "transcript": transcript,
                       "bound-utc": render_utc()})
        if after is not None:
            header["after"] = after

    return set_binding(sid, set_fields, repo)


def run_set(sid, key, value, repo=None) -> pathlib.Path:
    check_field(key, value)
    return set_binding(sid, lambda header, _s: header.__setitem__(key, value), repo)


def run_put_section(sid, name, body, repo=None) -> pathlib.Path:
    if not WORD_RE.fullmatch(name or ""):
        raise Refused(f"section name {name!r} is not one word, [a-z][a-z0-9-]*")
    lines = body.replace("\r\n", "\n").rstrip("\n").split("\n") if body.strip() else []
    if any(ln.startswith("## ") for ln in lines):
        raise Refused("a section body holds no `## ` line, which would open a section of its own")
    return set_binding(sid, lambda _h, sections: set_section(sections, name, lines), repo)


def run_put_card(sid, card, repo=None) -> pathlib.Path:
    """S1: the card view replaced by `card`, byte for byte, every byte above the marker kept."""
    return set_binding(sid, lambda _h, _s: None, repo, card=card)


def run_misses(since=None, repo=None) -> list:
    """S6: one `card miss —` line per undelivered replay, then `card misses — <n>`."""
    floor = None if since is None else parse_utc(since)
    if since is not None and floor is None:
        raise Refused(f"--since {since!r} is not a YYYY-MM-DDTHH:MM:SSZ stamp")
    folder = resolve_bindings_dir(repo)
    out = []
    for path in sorted(folder.glob("*.md")) if folder.is_dir() else []:
        header, sections = parse_binding(extract_card(path.read_bytes().decode("utf-8", "replace"))[0])
        bound = parse_utc(header.get("bound-utc"))
        if (header.get("source") not in REPLAYED_SOURCES or header.get("owner") not in ("yes", MACHINE)
                or bound is None):
            continue
        if floor is not None and bound < floor:
            continue
        why = None
        lines = read_section(sections, "delivery")
        failed = [ln for ln in lines if ln.startswith("not delivered — ")]
        if failed:
            why = failed[-1][len("not delivered — "):]
        elif not any(abs((parse_utc(ln.rsplit(" · ", 1)[-1]) or -1e18) - bound) <= DELIVERY_WINDOW_S
                     for ln in lines if ln.startswith("delivered — ")):
            why = "hook never ran"
        if why:
            out.append(f"card miss — {header.get('session')} · {header['source']} · {header['bound-utc']} · {why}")
    return out + [f"card misses — {len(out)}"]


def run_git(repo, *args, check=True) -> str:
    p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=120)
    if check and p.returncode != 0:
        raise Refused(f"git {' '.join(args)} exited {p.returncode}: {p.stderr.strip()[:200]}")
    return p.stdout


def write_checkpoint(sid, tree) -> str | None:
    """S8: the tree's tracked changes as a stash commit under `refs/gov/checkpoints/<sid>/<n>`, the line
    recorded in the binding's `## checkpoint`; None where nothing tracked changed. Moves no tree, index or branch."""
    k = sum(1 for ln in run_git(tree, "status", "--porcelain").splitlines() if ln and not ln.startswith("??"))
    if not k:
        return None
    sha = run_git(tree, "stash", "create", f"checkpoint {sid}").strip()
    if not sha:
        return None
    held = [r.rsplit("/", 1)[-1] for r in run_git(tree, "for-each-ref", "--format=%(refname)",
                                                  f"refs/gov/checkpoints/{sid}/").split()]
    n = 1 + max((int(x) for x in held if x.isdigit()), default=0)
    run_git(tree, "update-ref", f"refs/gov/checkpoints/{sid}/{n}", sha)
    line = f"checkpoint — {sha[:12]} · {k} path(s) · {render_utc()}"
    set_binding(sid, lambda _h, sections: set_section(sections, "checkpoint", [*read_section(sections, "checkpoint"),
                                                                                 line]), tree)
    return line


def read_item_tag(header, repo, here=HERE) -> str:
    """The item in flight: the act record's `item` for an act session, else the `next` item the loop kit's
    `position.py <slug> --json` names for the binding's build, else `none`."""
    act = header.get("act", NONE)
    if ACT_RE.fullmatch(act or ""):
        import act as act_records  # the kit's own act module, imported only for an act session
        rec = act_records.read_act(act, repo) or {}
        item = rec.get("item") or NONE
        return item if TAG_RE.fullmatch(item) else NONE
    build = header.get("build", NONE)
    if not SLUG_RE.fullmatch(build or "") or build == NONE:
        return NONE
    try:
        loop = launch.resolve_kit_dir("loop", "position.py", here)
        p = subprocess.run([sys.executable, str(loop / "position.py"), build, "--json"], cwd=repo,
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=POSITION_BOUND, stdin=subprocess.DEVNULL)
        item = ((json.loads(p.stdout) or {}).get("next") or {}).get("item") if p.returncode == 0 else None
    except (LookupError, OSError, ValueError, AttributeError, subprocess.TimeoutExpired):
        item = None
    return item if isinstance(item, str) and TAG_RE.fullmatch(item) else NONE


def run_precompact(payload, here=HERE) -> list:
    """S8: the checkpoint, then the one `compaction` journal line. -> the lines said."""
    sid = check_session_id(payload.get("session_id"))
    tree = resolve_session_tree(payload)
    trigger = payload.get("trigger")
    trigger = trigger if isinstance(trigger, str) and WORD_RE.fullmatch(trigger) else NONE
    said = []
    try:
        said.append(write_checkpoint(sid, tree) or "checkpoint — none: no tracked change in the tree")
    except (Refused, OSError, subprocess.SubprocessError) as exc:
        said.append(f"checkpoint — skipped: {exc}")
    held = read_binding(sid, tree)
    header = held[0] if held else {}
    build = header.get("build", NONE) if SLUG_RE.fullmatch(header.get("build", "")) else NONE
    item = read_item_tag(header, tree, here)
    journal.write_journal_line("compaction", {"session": sid, "build": build, "item": item, "trigger": trigger},
                               root=tree)
    said.append(f"compaction — journaled · build {build} · item {item} · trigger {trigger}")
    return said


# --------------------------------------------------------------------------------------------- the fixture

PLANTS = {
    "sources": "AC1: bind on each of five sources keeps started-utc and reads each source; GOV_ACT sets the owner; '..' writes nothing",
    "silent-replay": "AC3: a hook replay over an over-cap render prints card — not delivered and now —, exit 0, and records it; by hand, exit 2",
    "miss": "AC4: an undelivered resume is listed and a compaction delivered 5 s later is not",
    "compact-card": "AC5: a route names the build in the binding, and a compact replay prints the advanced build card",
    "precompact": "AC6: one compaction line, a checkpoint ref holding both edits, and the tree, index and branch unmoved",
    "card-cap": "AC8: a measured reattach-cap-bytes under the card refuses the append naming it; unmeasured, the cap — line names CARD_CAP_BYTES",
    "race": "AC9: bind and put-section started together twenty times keep both writes",
    "stale-break-race": "70 AC5: two writers against one stale lock, one judging it as the other breaks and takes it, twenty times keep both writes",
    "resume-tick-env": "77 AC1, AC2: the tick launcher's exports bind owner machine, an empty marker too; neither marker binds yes; GOV_ACT the act",
}


#: Every scratch directory a plant made, removed when the fixture ends.
SCRATCH = []


def build_scratch_dir(prefix) -> pathlib.Path:
    """A new directory under the temp dir, short-named, since a clone under a long path fails on Windows."""
    path = pathlib.Path(tempfile.mkdtemp(prefix=prefix))
    SCRATCH.append(path)
    return path


def remove_scratch_dirs() -> None:
    def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
        with contextlib.suppress(OSError):
            os.chmod(path, 0o700)
            func(path)
    while SCRATCH:
        shutil.rmtree(SCRATCH.pop(), onexc=remove_readonly)


def build_scratch_repo(files=None) -> pathlib.Path:
    """A scratch repository under the temp dir with one commit of `files` ({rel: text})."""
    root = build_scratch_dir("sb")
    run_git(root, "init", "-q")
    for k, v in (("user.email", "fx@test"), ("user.name", "fx"), ("commit.gpgsign", "false")):
        run_git(root, "config", k, v)
    for rel, text in (files or {"README.md": "fixture\n"}).items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_bytes(text.encode("utf-8"))
    run_git(root, "add", "-A")
    run_git(root, "commit", "-q", "--no-verify", "-m", "fixture")
    return root


def run_cli(repo, *args, stdin=b"", env=None) -> tuple[int, str]:
    p = subprocess.run([sys.executable, str(HERE / "session_binding.py"), *args], cwd=repo, input=stdin,
                       capture_output=True, timeout=120, env=env)
    return p.returncode, (p.stdout + p.stderr).decode("utf-8", "replace")


def render_payload(sid, source, repo, transcript="") -> bytes:
    return json.dumps({"session_id": sid, "source": source, "cwd": str(repo), "transcript_path": transcript,
                       "hook_event_name": "SessionStart"}).encode("utf-8")


def derive_fixture_env() -> dict:
    """This process's environment with neither launch marker, so a plant binds as a hand-started session."""
    return {k: v for k, v in os.environ.items() if k not in ("GOV_ACT", "GOV_SESSION_KIND")} | {"GOV_NODE": "fx"}


def read_launcher_exports(script) -> dict:
    """Each literal `export NAME=value` the tick's launcher block writes; a `%q`-quoted value is skipped."""
    text = pathlib.Path(script).read_text(encoding="utf-8").replace("\r\n", "\n")
    start = text.find("# THE LAUNCHER")
    block = text[start:text.find('> "$launcher"', start)] if start >= 0 else ""
    return dict(re.findall(r"printf 'export ([A-Z_][A-Z0-9_]*)=([^%'\\]*)\\n'", block))


def check_plant_resume_tick_env() -> tuple[bool, str]:
    """TOOL-dWellOiledMachine-77 AC1, AC2: the tick's launcher environment binds `machine`; neither marker, `yes`."""
    try:
        tick = launch.resolve_kit_dir("unattended", "resume-tick.sh", HERE) / "resume-tick.sh"
    except LookupError:
        return True, "skipped — no unattended kit's resume-tick.sh beside this kit"
    exports = read_launcher_exports(tick)
    repo, env = build_scratch_repo(), derive_fixture_env()
    seen = {}
    for sid, add in (("s-tick", exports), ("s-hand", {}),
                     ("s-act", {"GOV_ACT": "act-0123456789ab", "GOV_SESSION_KIND": "act"})):
        rc, said = run_cli(repo, "bind", stdin=render_payload(sid, "resume", repo), env=env | add)
        held = read_binding(sid, repo)
        seen[sid] = (rc, *(held[0].get(k) for k in ("owner", "act"))) if held else (rc, said.strip()[-120:], None)
    run_bind(json.loads(render_payload("s-empty", "startup", repo)), env | {"GOV_SESSION_KIND": ""}, repo)
    seen["s-empty"] = (0, read_binding("s-empty", repo)[0].get("owner"), NONE)
    want = {"s-tick": (0, MACHINE, NONE), "s-hand": (0, "yes", NONE), "s-act": (0, "act-0123456789ab", "act-0123456789ab"),
            "s-empty": (0, MACHINE, NONE)}
    return seen == want, (f"launcher exports {' '.join(sorted(exports)) or 'none'} · "
                          + " · ".join(f"{sid} owner {v[1]} act {v[2]}" for sid, v in seen.items()))


def check_plant_sources() -> tuple[bool, str]:
    repo = build_scratch_repo()
    sid, tx = "s-sources", repo / "tx.jsonl"
    tx.write_text('{"sessionId": "s-before", "type": "summary"}\n', encoding="utf-8")
    env = derive_fixture_env()
    seen, started, rc_all = [], None, []
    for source in ("startup", "resume", "clear", "compact", "fork"):
        rc, _said = run_cli(repo, "bind", stdin=render_payload(sid, source, repo, str(tx)), env=env)
        rc_all.append(rc)
        held = read_binding(sid, repo)
        if held is None:
            return False, f"no record after bind on {source}"
        started = started or held[0].get("started-utc")
        seen.append((held[0].get("source"), held[0].get("started-utc") == started, held[0].get("after")))
    rc, _said = run_cli(repo, "bind", stdin=render_payload(sid, "resume", repo), env=env | {"GOV_ACT": "act-0123456789ab"})
    owner = read_binding(sid, repo)[0].get("owner")
    folder = resolve_bindings_dir(repo)
    before = sorted(p.name for p in folder.iterdir())
    rc_bad, said_bad = run_cli(repo, "bind", stdin=render_payload("a..b", "startup", repo), env=env)
    after = sorted(p.name for p in folder.iterdir())
    ok = (rc_all == [0] * 5 and [s[0] for s in seen] == ["startup", "resume", "clear", "compact", "fork"]
          and all(s[1] for s in seen) and seen[1][2] == "s-before" and rc == 0 and owner == "act-0123456789ab"
          and rc_bad == 2 and before == after and "'..'" in said_bad)
    return ok, (f"sources {' '.join(s[0] for s in seen)} · started-utc kept {all(s[1] for s in seen)} · after "
                f"{seen[1][2]} · GOV_ACT owner {owner} · '..' exit {rc_bad}, files {len(before)}->{len(after)}")


def check_plant_miss() -> tuple[bool, str]:
    repo = build_scratch_repo()
    env = derive_fixture_env()
    for sid, source in (("s-missed", "resume"), ("s-delivered", "compact")):
        run_bind(json.loads(render_payload(sid, source, repo)), env, repo)
    bound = parse_utc(read_binding("s-delivered", repo)[0]["bound-utc"])
    run_put_section("s-delivered", "delivery", f"delivered — compact · 3911 · {render_utc(bound + 5)}\n", repo)
    rc, said = run_cli(repo, "misses")
    lines = said.strip().splitlines()
    misses = [ln for ln in lines if ln.startswith("card miss — ")]
    ok = (rc == 0 and len(misses) == 1 and misses[0].startswith("card miss — s-missed · resume · ")
          and misses[0].endswith(" · hook never ran") and lines[-1] == "card misses — 1")
    return ok, " | ".join(lines)


def check_plant_precompact() -> tuple[bool, str]:
    repo = build_scratch_repo({"a.txt": "a\n", "b.txt": "b\n"})
    stub = build_scratch_dir("sbk")
    loop_dir = stub / launch.resolve_kit_dir("loop", "position.py", HERE).name
    loop_dir.mkdir()
    (loop_dir / "position.py").write_text(
        'import json\nprint(json.dumps({"next": {"item": "item.fx.unit-pass"}}))\n', encoding="utf-8")
    sid = "s-compact"
    env = derive_fixture_env()
    run_bind(json.loads(render_payload(sid, "startup", repo)), env, repo)
    run_set(sid, "build", "fx", repo)
    (repo / "a.txt").write_text("a edited\n", encoding="utf-8")
    (repo / "b.txt").write_text("b edited\n", encoding="utf-8")
    state = lambda: (run_git(repo, "status", "--porcelain"), run_git(repo, "rev-parse", "HEAD"),  # noqa: E731
                     run_git(repo, "ls-files", "-s"))
    before = state()
    said = run_precompact({"session_id": sid, "trigger": "auto", "cwd": str(repo), "transcript_path": ""},
                          here=stub / HERE.name)
    after = state()
    log = journal.resolve_journal_root(repo) / journal.PRODUCER_FILES[journal.PRODUCER]
    lines = [ln for ln in log.read_text(encoding="utf-8").splitlines() if "class=compaction" in ln]
    want = (f"session={sid}", "build=fx", "item=item.fx.unit-pass", "trigger=auto")
    ref = run_git(repo, "rev-parse", "--verify", "-q", f"refs/gov/checkpoints/{sid}/1", check=False).strip()
    held = {f: run_git(repo, "show", f"{ref}:{f}", check=False) for f in ("a.txt", "b.txt")} if ref else {}
    section = read_section(read_binding(sid, repo)[1], "checkpoint")
    ok = (len(lines) == 1 and all(w in lines[0] for w in want) and bool(ref)
          and held == {"a.txt": "a edited\n", "b.txt": "b edited\n"} and before == after
          and len(section) == 1 and section[0].startswith(f"checkpoint — {ref[:12]} · 2 path(s) · "))
    return ok, f"{len(lines)} compaction line(s) · ref {ref[:12] or 'none'} · tree unmoved {before == after} · " + " · ".join(said)


def run_race_round(repo, sid, prefix) -> bool:
    env = derive_fixture_env()
    procs = [subprocess.Popen([sys.executable, *prefix, "bind"], cwd=repo, stdin=subprocess.PIPE, env=env,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL),
             subprocess.Popen([sys.executable, *prefix, "put-section", sid, "delivery"], cwd=repo,
                              stdin=subprocess.PIPE, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)]
    procs[0].stdin.write(render_payload(sid, "startup", repo))
    procs[1].stdin.write(f"delivered — startup · 1 · {render_utc()}\n".encode("utf-8"))
    for p in procs:
        p.stdin.close()
    for p in procs:
        p.wait(timeout=120)
    held = read_binding(sid, repo)
    return bool(held) and held[0].get("source") == "startup" and bool(read_section(held[1], "delivery"))


def check_plant_race() -> tuple[bool, str]:
    repo = build_scratch_repo()
    locked = sum(run_race_round(repo, f"s-race-{i}", (str(HERE / "session_binding.py"),)) for i in range(20))
    # The planted writer without the lock, the red case: it may or may not lose a write on a given run,
    # so its count is said and never graded.
    bare = ("-c", "import contextlib, sys; sys.path.insert(0, sys.argv[1]); import session_binding as s; "
                  "s.hold_lock = lambda *a, **k: contextlib.nullcontext(); sys.argv[1:2] = []; "
                  "sys.exit(s.main(sys.argv[1:]))", str(HERE))
    unlocked = sum(run_race_round(repo, f"s-bare-{i}", bare) for i in range(20))
    return locked == 20, f"locked: {locked} of 20 kept both writes · unlocked control: {20 - unlocked} of 20 lost one"


def run_stale_break_round(repo, sid) -> str:
    """One round of TOOL-dWellOiledMachine-70 AC5: writer b judges `<sid>.lock`, planted stale, and before it breaks
    it writer a breaks it and takes it, holding it 0.3 s while it writes -> '' where the record holds both writes,
    else what went wrong."""
    lock = resolve_binding_path(sid, repo).with_name(f"{sid}.lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    lock.write_bytes(b"pid 1\nstarted 2000-01-01T00:00:00Z\n")
    os.utime(lock, (time.time() - 600,) * 2)
    inside, real_stat, said = threading.Event(), pathlib.Path.stat, []

    def add_section_a(_header, sections):
        inside.set()
        time.sleep(0.3)
        set_section(sections, "a", ["a"])

    def run_writer(name, change):
        try:
            set_binding(sid, change, repo)
        except Exception as exc:  # noqa: BLE001 — a writer that raised is a missed round, named
            said.append(f"{name} {type(exc).__name__}: {exc}")

    writer_a = threading.Thread(target=run_writer, args=("a", add_section_a))
    writer_b = threading.Thread(target=run_writer, args=("b", lambda _h, sections: set_section(sections, "b", ["b"])))

    def read_stat_then_take(self, *args, **kwargs):
        got = real_stat(self, *args, **kwargs)
        if self == lock and threading.current_thread() is writer_b and writer_a.ident is None:
            writer_a.start()   # b has judged the stale lock; a breaks it and holds it before b goes on
            inside.wait(10)
        return got

    pathlib.Path.stat = read_stat_then_take
    try:
        writer_b.start()
        writer_b.join(60)
    finally:
        pathlib.Path.stat = real_stat
    if writer_a.ident is not None:
        writer_a.join(60)
    held = read_binding(sid, repo)
    if not held or not read_section(held[1], "a") or not read_section(held[1], "b"):
        said.append("the record lost a write" if held else "no record")
    return "; ".join(said)


def check_plant_stale_break_race() -> tuple[bool, str]:
    """TOOL-dWellOiledMachine-70 AC5: two writers against one stale lock, twenty times."""
    repo = build_scratch_repo()
    missed = [m for m in (run_stale_break_round(repo, f"s-stale-{i}") for i in range(20)) if m]
    return not missed, (f"{20 - len(missed)} of 20 kept both writes, the live lock unbroken"
                        f"{' · ' + missed[0] if missed else ''}")


# The card plants run the kickoff kit's manifest-check.sh in a local clone of the repository holding this kit,
# the working tree's copies of this kit and of that script laid over the clone, its remote removed so no
# card ref can be pushed anywhere, and its `.unattended.conf` dropped so no card write starts the driver.
def build_card_clone() -> tuple[pathlib.Path | None, str]:
    src = run_git(HERE, "rev-parse", "--show-toplevel").strip()
    mc = [p for p in run_git(src, "ls-files", "--", "*session-kickoff/manifest-check.sh").split("\n") if p]
    if len(mc) != 1:
        return None, "no one manifest-check.sh is tracked beside this kit, so the card plants have no card writer"
    clone = build_scratch_dir("sbc") / "c"
    run_git(src, "clone", "-q", "--local", "--no-checkout", src, str(clone))
    run_git(clone, "checkout", "-q", "HEAD")
    for k, v in (("user.email", "fx@test"), ("user.name", "fx"), ("commit.gpgsign", "false")):
        run_git(clone, "config", k, v)
    run_git(clone, "remote", "remove", "origin", check=False)
    kit_rel = HERE.relative_to(pathlib.Path(src)).as_posix()
    for f in HERE.iterdir():
        if f.is_file():
            shutil.copyfile(f, clone / kit_rel / f.name)
    shutil.copytree(HERE / "harnesses", clone / kit_rel / "harnesses", dirs_exist_ok=True)
    shutil.copyfile(pathlib.Path(src) / mc[0], clone / mc[0])
    with contextlib.suppress(FileNotFoundError):
        (clone / ".unattended.conf").unlink()
    run_git(clone, "add", "-A")
    run_git(clone, "commit", "-q", "--no-verify", "--allow-empty", "-m", "fixture: the working tree's kit")
    return clone, mc[0]


def run_card(clone, mc, args, stdin=b"", env_add=None) -> tuple[int, str]:
    import hosts  # the kit's bash resolver, which runs each candidate
    env = {k: v for k, v in os.environ.items() if k not in ("GOV_ACT", "GOV_SESSION_KIND", "CARD_CAP_BYTES",
                                                             "GOV_HARNESS_TABLES")}
    branch = run_git(clone, "rev-parse", "--abbrev-ref", "HEAD").strip()
    env |= {"GOV_NODE": "fx", "GOV_DEFAULT_BRANCH": branch, **(env_add or {})}
    p = subprocess.run([hosts.resolve_bash(), str(clone / mc), *args], cwd=clone, input=stdin, capture_output=True,
                       timeout=600, env=env)
    return p.returncode, (p.stdout + p.stderr).decode("utf-8", "replace").replace("\r\n", "\n")


def check_plant_silent_replay() -> tuple[bool, str]:
    clone, mc = build_card_clone()
    if clone is None:
        return True, f"skipped — {mc}"
    sid = "s-silent"
    rc, said = run_card(clone, mc, ["--card", "--replay"], render_payload(sid, "compact", clone), {"CARD_CAP_BYTES": "100"})
    held = read_binding(sid, clone)
    delivery = read_section(held[1], "delivery") if held else []
    rc_hand, said_hand = run_card(clone, mc, ["--card", "--replay", "--session", sid + "-h"], b"", {"CARD_CAP_BYTES": "100"})
    ok = (rc == 0 and "card — not delivered · " in said and any(ln.startswith("now — ") for ln in said.splitlines())
          and len(delivery) == 1 and delivery[0].startswith("not delivered — ") and rc_hand == 2)
    shown = next((ln for ln in said.splitlines() if ln.startswith("card — not delivered")), "no not-delivered line")
    return ok, f"hook exit {rc} · {shown} · delivery {delivery} · by hand exit {rc_hand}"


def extract_card_startup(lines) -> list:
    """A card's startup lines: up to the first line after its `recent —` log that is no `<sha> ` line, as the
    kickoff kit's CARD_PARTS_AWK splits a card."""
    inlog = False
    for i, ln in enumerate(lines):
        if ln.startswith("recent —"):
            inlog = True
        elif inlog and not re.match(r"[0-9a-f]{7,40} ", ln):
            return lines[:i]
    return list(lines)


def check_plant_compact_card() -> tuple[bool, str]:
    clone, mc = build_card_clone()
    if clone is None:
        return True, f"skipped — {mc}"
    spec = "memory/builds/fx/spec/2026-12-06-spec-TOOL-zSessionFixture-1.md"
    brief = "memory/builds/fx/prompts/2026-12-06-prompt-TOOL-zSessionFixture-1-brief.md"
    for rel, text in ((spec, "# TOOL-zSessionFixture-1 — a fixture unit\n\n**Status:** SPECCED · rev-1 · 2026-12-06 · node z · Tier-1\n"),
                      (brief, "# Brief — fx: a fixture\n\n**Serves:** research TOOL-zSessionFixture-1\n")):  # census: kept cause-writer fixture: a record head its fixture plants
        (clone / rel).parent.mkdir(parents=True, exist_ok=True)
        (clone / rel).write_text(text, encoding="utf-8", newline="\n")
    run_git(clone, "add", "-A")
    run_git(clone, "commit", "-q", "--no-verify", "-m", "fixture: build fx, one unit and its brief")
    head = run_git(clone, "rev-parse", "HEAD").strip()
    sid, env = "s-route", derive_fixture_env()
    run_bind(json.loads(render_payload(sid, "startup", clone)), env, clone)
    rc_w, said_w = run_card(clone, mc, ["--card", "--write"], render_payload(sid, "startup", clone))
    task = ("## task\n- **Title:** t\n- **Goal (1–2 sentences):** a fixture kickoff\n- **IN scope:** the card\n"
            "- **OUT / non-goals** (explicit cut-line): the rest\n- **To-do:** append the route\n"
            "- **Reuse:** the card door\n- **Acceptance check** (the observation that proves THIS change): the replay\n"
            "- **Gates it must pass:** the fixture\n## read\n- `AGENTS.md:1`\n"
            f"READY — fx · node z · fixture · base {head} · Tier-1 · gates x\n")
    rc_k, said_k = run_card(clone, mc, ["--card", "--append", "--session", sid], task.encode("utf-8"))
    route = f"## route\n- build: fx\n- unit: TOOL-zSessionFixture-1 · spec {spec}\n- brief: {brief}\n"
    rc_r, said_r = run_card(clone, mc, ["--card", "--append", "--session", sid], route.encode("utf-8"))
    bound = read_binding(sid, clone)[0].get("build")
    # The build card, advanced: the local-clone store a replay reads where no remote answers, written twice.
    common = pathlib.Path(run_git(clone, "rev-parse", "--path-format=absolute", "--git-common-dir").strip())
    card = (read_card_view(sid, clone) or ("", ""))[0].replace("\r\n", "\n").split("\n")
    startup = extract_card_startup(card[1:])

    # Its `## pointers` item line is what a session card holding a real READY line adopts from it, and a card
    # holding none adopts its whole tail.
    def write_build_card(step):
        text = "\n".join(["# card-ref local", f"card — fx · step {step} · published 2026-12-06T00:00:00+0000 · by fx",
                          *startup, "## pointers", f"item — item.fx.step-{step} · at {head[:8]}", "READY — none yet", ""])
        (common / "orientation" / "fx.md").write_text(text, encoding="utf-8", newline="\n")

    write_build_card("one")
    write_build_card("two")
    rc_p, said_p = run_card(clone, mc, ["--card", "--replay"], render_payload(sid, "compact", clone))
    # S7's own half: a session card holding no route, whose binding names the build.
    sid2 = "s-bound"
    run_bind(json.loads(render_payload(sid2, "startup", clone)), env, clone)
    run_card(clone, mc, ["--card", "--write"], render_payload(sid2, "startup", clone))
    run_set(sid2, "build", "fx", clone)
    rc_q, said_q = run_card(clone, mc, ["--card", "--replay"], render_payload(sid2, "compact", clone))
    step_two = "item — item.fx.step-two · "
    ok = (rc_w == 0 and rc_k == 0 and rc_r == 0 and bound == "fx" and rc_p == 0 and step_two in said_p
          and "\ncard — fx · " in "\n" + said_p and rc_q == 0 and step_two in said_q and "\ncard — fx · " in "\n" + said_q)
    if not ok:
        shown = lambda said: [ln for ln in said.splitlines() if ln.startswith(("card — ", "item — "))]  # noqa: E731
        return False, (f"write {rc_w} · kickoff {rc_k} · route {rc_r} · binding build {bound} · replay {rc_p} "
                       f"{shown(said_p)} · bound replay {rc_q} {shown(said_q)}")
    return True, (f"binding build {bound} · the route's replay prints step two and its card — line · the binding's "
                  f"build replays it for a card holding no route")


def check_plant_card_cap() -> tuple[bool, str]:
    clone, mc = build_card_clone()
    if clone is None:
        return True, f"skipped — {mc}"
    shipped = (HERE / "harnesses" / "claude-code.toml").read_text(encoding="utf-8").replace("\r\n", "\n")
    row = 'name = "reattach-cap-bytes"\nvalue = "unmeasured"'
    if row not in shipped:
        return False, "the shipped claude-code table seeds no unmeasured reattach-cap-bytes row"
    tables = build_scratch_dir("sbt")
    (tables / "claude-code.toml").write_text(shipped.replace(row, 'name = "reattach-cap-bytes"\nvalue = "4096"\n'
                                             'measured-on = "2026-12-06"\nbinary-version = "2.1.0"'),
                                             encoding="utf-8", newline="\n")
    sid = "s-cap"
    rc_w, said_w = run_card(clone, mc, ["--card", "--write"], render_payload(sid, "startup", clone))
    body = ("## notes\n- `AGENTS.md:1`\n" + "filler words for the cap\n" * 200)[:4999] + "\n"   # ASCII: 5000 bytes
    rc_a, said_a = run_card(clone, mc, ["--card", "--append", "--session", sid], body.encode("utf-8"),
                            {"GOV_HARNESS_TABLES": str(tables)})
    sid2 = "s-unmeasured"
    rc_u, _said_u = run_card(clone, mc, ["--card", "--write"], render_payload(sid2, "startup", clone))
    cap = next((ln for ln in (read_card_view(sid2, clone) or ("", ""))[0].splitlines()
                if ln.startswith("cap — ")), "no cap — line")
    p = subprocess.run([sys.executable, str(HERE / "harness.py"), "--check"], capture_output=True, timeout=120)
    ok = (rc_w == 0 and rc_a == 2 and all(w in said_a for w in ("reattach-cap-bytes", "4096", "5000"))
          and rc_u == 0 and "CARD_CAP_BYTES" in cap and p.returncode == 0 and len(body.encode()) == 5000)
    refusal = next((ln for ln in said_a.splitlines() if "reattach-cap-bytes" in ln), said_a.strip()[-200:])
    return ok, f"write {rc_w} · append exit {rc_a}: {refusal} · unmeasured: {cap} · harness --check exit {p.returncode}"


def run_fixture(plant=None) -> int:
    if plant is not None and plant not in PLANTS:
        print(f"{SAY}: no plant {plant!r}; the plants are {', '.join(PLANTS)}")
        return 2
    funcs = {"sources": check_plant_sources, "silent-replay": check_plant_silent_replay,
             "miss": check_plant_miss, "compact-card": check_plant_compact_card,
             "precompact": check_plant_precompact, "card-cap": check_plant_card_cap, "race": check_plant_race,
             "stale-break-race": check_plant_stale_break_race, "resume-tick-env": check_plant_resume_tick_env}
    bad = 0
    for name in [plant] if plant else list(PLANTS):
        try:
            ok, said = funcs[name]()
        except (Refused, OSError, ValueError, subprocess.SubprocessError, LookupError) as exc:
            ok, said = False, f"raised {type(exc).__name__}: {exc}"
        finally:
            remove_scratch_dirs()
        bad += not ok
        print(f"{SAY}: {name} · {said} · {'held' if ok else 'MISSED'}", flush=True)
    return 1 if bad else 0


# >>> suite_grant_py — canonical copy: suite_grant.py in gov's lib dir (byte-identical; gated)
def check_suite_grant(name, covers):
    """Return when this launch may run the suite <name>; else print the refusal and exit 77."""
    import os
    import re
    import sys
    import time
    if not os.environ.get("CLAUDECODE"):
        return
    life = 43200
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sid):
        sid = ""
    now = int(time.time())
    common = ""
    if sid:
        # walk up from the suite's own directory to the nearest .git; a FILE means a linked
        # worktree: its gitdir line, then the commondir file beside it, relative to the file's dir
        d = os.path.abspath(os.path.dirname(sys.argv[0]) or ".")
        while True:
            dot = os.path.join(d, ".git")
            if os.path.isdir(dot):
                common = dot
                break
            if os.path.isfile(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                if not line.startswith("gitdir: ") or len(line) == len("gitdir: "):
                    break
                g = line[len("gitdir: "):]
                if not re.match(r"/|[A-Za-z]:", g):
                    g = os.path.join(d, g)
                try:
                    with open(os.path.join(g, "commondir"), encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                common = g if not line else line if re.match(r"/|[A-Za-z]:", line) else os.path.join(g, line)
                break
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    if common:
        try:
            with open(os.path.join(common, "suite-grants", sid + ".tsv"), encoding="utf-8",
                      errors="replace", newline="") as fh:
                for raw in fh:
                    at, s, names = (re.split(r"\t+", raw.rstrip("\n").strip("\t"), maxsplit=2) + ["", ""])[:3]
                    names = names.rstrip("\r")
                    if not at.isdigit() or not at.isascii():
                        continue
                    if s == sid and 0 <= now - int(at) <= life:
                        if (" %s " % name) in (" %s " % names) or " all " in (" %s " % names):
                            return
        except OSError:
            pass
    sys.stdout.flush()
    sys.stdout.buffer.write(("skipped — %s · owner opt-in absent\n  %s covers %s. To let an agent run it "
                             "in this session, the owner types this line in chat: slow suites: %s\n"
                             % (name, name, covers, name)).encode("utf-8"))
    sys.stdout.buffer.flush()
    sys.exit(77)
# <<< suite_grant_py


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8", newline="\n")
    verb = argv[0] if argv else ""
    hook = verb in ("bind", "precompact")
    try:
        if verb == "--fixture" and len(argv) in (1, 3) and (len(argv) == 1 or argv[1] == "--plant"):
            if len(argv) == 1:
                check_suite_grant(os.path.basename(sys.argv[0]), "the runtime session-binding fixtures leg")
                os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
            return run_fixture(argv[2] if len(argv) == 3 else None)
        if verb == "bind" and len(argv) == 1:
            run_bind(read_payload(sys.stdin.buffer.read()))
            return 0
        if verb == "precompact" and len(argv) == 1:
            print("\n".join(run_precompact(read_payload(sys.stdin.buffer.read()))))
            return 0
        if verb == "set" and len(argv) == 4:
            run_set(check_session_id(argv[1]), argv[2], argv[3])
            return 0
        if verb == "put-section" and len(argv) == 3:
            run_put_section(check_session_id(argv[1]), argv[2], sys.stdin.buffer.read().decode("utf-8", "replace"))
            return 0
        if verb == "put-card" and len(argv) == 2:
            run_put_card(check_session_id(argv[1]), sys.stdin.buffer.read().decode("utf-8", "replace"))
            return 0
        if verb == "path" and len(argv) == 2:
            print(resolve_binding_path(argv[1]).as_posix())
            return 0
        if verb == "read" and len(argv) == 3 and argv[2] == "--card":
            view = read_card_view(check_session_id(argv[1]))
            if view is None:
                raise Refused(f"no card for session {argv[1]}: its binding holds no card view and no legacy card exists")
            if view[1]:
                print(f"{SAY}: {view[1]}", file=sys.stderr)
            sys.stdout.write(view[0])
            return 0
        if verb == "read" and len(argv) == 2:
            held = read_binding_card(check_session_id(argv[1]))
            if held is None:
                raise Refused(f"no binding for session {argv[1]}")
            sys.stdout.write(render_binding(*held))
            return 0
        if verb == "misses" and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--since")):
            print("\n".join(run_misses(argv[2] if len(argv) == 3 else None)))
            return 0
    except (Refused, ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f"{SAY} — refused · {exc}", file=sys.stderr if hook else sys.stdout)
        return 2
    print(__doc__.split("\n\n")[3], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
