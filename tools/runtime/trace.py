#!/usr/bin/env python3
"""trace.py — `gov trace <key>` and `gov why <key>` over the tracked records, the commits, the journals and
the act's transcript, on one timeline engine bounded by `trace.rows` (TOOL-dWellOiledMachine-34).

    python trace.py trace <key>     every event naming the key, one row each, oldest first
    python trace.py why <key>       the key's causes, one hop per record, upward
    python trace.py --fixture       AC1 to AC3 over a scratch clone under the temp directory

A key is an act id (`act-<12 hex>`), a harness session id, a commit sha, a record id or an item instance
key. It reaches git as ONE argument, fixed-string or escaped, never through a shell.

THE TRACE reads each source once: one `git grep` over the tracked `*.md` files for the head edge lines naming
the key as a whole token (`**Caused-by:**`, `**Made-by:**`, `**Serves:**`, the typed kinds' `- **Made-by:**`
and `- **Caused-by:**`, and the act record's `Act`, `Session`, `Cause` and `Transcript` fields), the adding
commit of every hit's path in one `git log --diff-filter=A`; the act's pending record through `act.read_act`;
the commits whose `Gov-Act:` or `Gov-Session:` trailer names the key or its act, through
`bindings.read_commits`; the journal lines keyed `act=` or `session=` for either, through `read_journal`,
over every producer file; and the act's transcript, found on this node by the `session_glob_py` block. A key
that resolves to an act (a commit's `Gov-Act:`, a record's `Act` field, a pending record's `session`) is
grepped once more, so a trace runs at most two record greps. The key's own record adds its upward edges.

EVERY ROW IS FILLED: `<utc> · <source> · <kind> · <subject> · <detail>`. A transcript on a node other than
this one reads `not-local: node <x>`; a journal line older than `runtime.journal`'s window reads `pruned`;
an empty cell raises, so no row prints with a hole. The rows go through `derive_timeline`, which keeps the
newest `trace.rows` (60, 120 or all; a refused read is 120 with one `trace — NOTE ·` line) and the cut is
said: `trace — <n> earlier row(s) beyond trace.rows <k>`.

THE WHY CHAIN walks upward from the key: an act's pending record first, then the record file
`read_record_path` finds, whose `Cause` (the item instance key), `Work-order`, `Caused-by` and spec status
tail (`closes`, `advances`) are the next hops, until a record names no cause or a key repeats. It prints
`why — <hop> · <id> · <source>`, and a key no tracked file and no pending record holds
`why — end · <id> · no record`.

WHAT IT DOES NOT CHECK: a record naming the key in its prose alone, or an untracked record; a header form
`tree_lib.read_header_edges` gains after this pattern was written; whether a pruned journal line was
deleted or only sits outside the window; and a transcript's content, which it never reads.
"""
from __future__ import annotations

import datetime
import os
import pathlib
import re
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act as act_mod  # noqa: E402 - the kit's pending-act reader
import bindings  # noqa: E402 - the kit's trailer reader
import journal  # noqa: E402 - the journal grammar and its reader

ROWS_KEY = "trace.rows"
ROWS_DEFAULT = 120
ROWS_VALUES = ("60", "120", "all")
GIT_BOUND = 120  # seconds one git read may take
# A key is one token: no whitespace, no leading dash (it is never an option), at most 256 characters.
KEY_RE = re.compile(r"[^\s-]\S{0,255}")
SHA_RE = re.compile(r"[0-9a-f]{7,40}")
EDGE_FIELDS = ("Caused-by", "Made-by", "Serves", "Act", "Session", "Cause", "Transcript")
# The forms `tree_lib.read_header_edges` reads, the bare and commented header lines and the typed `- ` fields.
EDGE_LINE_RE = re.compile(r"^[ \t]*(?:#+|//|;)?[ \t]*(?:- )?\*\*(%s):\*\*[ \t]+(.*\S)" % "|".join(EDGE_FIELDS))
TOKEN_SPLIT_RE = re.compile(r"[\s`,;()=:]+")
TYPED_FIELD_RE = re.compile(r"^- \*\*([A-Za-z-]+):\*\* (.+)$")
HEAD_LINES = 30
STATUS_RE = re.compile(r"^\*\*Status:\*\* (.+)$", re.M)
TRAILERS = ("Gov-Act", "Gov-Session", "Pass")


# ------------------------------------------------------------------------------------------ the engine
# >>> timeline_py — canonical copy: trace.py in the runtime kit (byte-identical; gated)
def derive_timeline(events, rows):
    """`(kept, hidden)`: `events` ordered by `(t, source, kind)`, a stable sort, so events equal on
    all three keep the order they came in. `rows` is `all`, keeping every one, or a number, keeping
    the newest `rows`; `hidden` counts the earlier ones it cut, 0 under `all`."""
    ordered = sorted(events, key=lambda e: (e["t"], e["source"], e["kind"]))
    if rows == "all" or len(ordered) <= int(rows):
        return ordered, 0
    cut = len(ordered) - int(rows)
    return ordered[cut:], cut
# <<< timeline_py


# >>> session_glob_py — canonical copy: extract.py in the runlog kit (byte-identical; gated)
def resolve_projects_root(env=None, platform=None, override=None):
    """Where Claude Code keeps its transcripts: `override`, else `$CLAUDE_CONFIG_DIR/projects`, else the
    profile's `.claude/projects`. Every root is read from `env`, so a caller can aim all of them."""
    import os
    import pathlib
    import sys
    if override:
        return pathlib.Path(override)
    env = os.environ if env is None else env
    plat = sys.platform if platform is None else platform
    if env.get("CLAUDE_CONFIG_DIR"):
        return pathlib.Path(env["CLAUDE_CONFIG_DIR"]) / "projects"
    home = (env.get("USERPROFILE") or env.get("HOME")) if plat.startswith("win") else env.get("HOME")
    if not home:
        raise ValueError("runlog: no transcripts root resolves: CLAUDE_CONFIG_DIR and the profile's "
                         "home are both unset; pass --transcripts")
    return pathlib.Path(home) / ".claude" / "projects"


def read_session_hits(sid, projects_root):
    """The main transcripts of `sid`, sorted, found by ONE glob of `<projects_root>/*/<sid>.jsonl`.

    The id is shape-checked before any path sees it, a lowercase UUID, and a hit resolving outside
    the root is refused by name: ValueError for both. No hit is an empty list, a state and not a
    refusal (TOOL-dWellOiledMachine-34 S2)."""
    import pathlib
    import re
    if not isinstance(sid, str) or re.fullmatch(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", sid) is None:
        raise ValueError(f"runlog: {str(sid)[:80]!r} is not a session id; a session id is a lowercase "
                         "UUID, and nothing else reaches a path")
    root = pathlib.Path(projects_root)
    inside = root.resolve()
    hits = sorted(root.glob(f"*/{sid}.jsonl"))
    outside = []
    for hit in hits:
        try:
            if not hit.resolve().is_relative_to(inside):
                outside.append(hit)
        except OSError:
            outside.append(hit)
    if outside:
        raise ValueError(f"runlog: session {sid} resolves outside the transcripts root through "
                         f"{len(outside)} project dir(s), and nothing outside the root is read")
    return hits
# <<< session_glob_py


# ------------------------------------------------------------------------------------------ the reads
def run_git(repo, argv, ok=(0,)):
    """git's stdout as text, read by the trailer reader's pinned form (no replace ref, no graft, no
    inherited GIT_DIR); ValueError where the exit is not in `ok`."""
    env = {k: v for k, v in os.environ.items() if k not in bindings.GIT_ENV_LEAKS}
    env["GIT_GRAFT_FILE"] = "/dev/null"
    p = subprocess.run(["git", "--no-replace-objects", "-c", "core.quotepath=off", "-C", str(repo), *argv],
                       capture_output=True, env=env, timeout=GIT_BOUND, stdin=subprocess.DEVNULL)
    if p.returncode not in ok:
        raise ValueError("trace — refused · `git %s` exited %d: %s" % (
            argv[0], p.returncode, p.stderr.decode("utf-8", "replace").strip()[:200]))
    return p.stdout.decode("utf-8", "replace")


def read_trace_rows(repo):
    """-> (rows, note): `trace.rows` as `policy.py get` prints it in the repository at `repo`, read once
    per verb as a process, 60 or 120 as a number and `all` as the word. A refused read is 120, its reason
    in `note` (S1)."""
    try:
        kit = journal.resolve_kit_dir("policy", "policy.py", HERE)
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", ROWS_KEY], cwd=repo, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=journal.GET_BOUND,
                           stdin=subprocess.DEVNULL)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        return ROWS_DEFAULT, "%s is unread, so %d applies: %s" % (ROWS_KEY, ROWS_DEFAULT, exc)
    value = p.stdout.strip()
    if p.returncode != 0 or value not in ROWS_VALUES:
        why = (p.stderr or "").strip().splitlines()[-1:] or ["policy.py get printed %r" % value[:40]]
        return ROWS_DEFAULT, "%s is unread, so %d applies: %s" % (ROWS_KEY, ROWS_DEFAULT, why[0])
    return ("all" if value == "all" else int(value)), ""


def derive_ere(text):
    """`text` as a POSIX extended regular expression matching it literally."""
    return re.sub(r"([.^$*+?()\[\]{}|\\])", r"\\\1", text)


def check_token(value, key):
    """Whether `key` is a whole token of an edge line's value."""
    return key in TOKEN_SPLIT_RE.split(value)


def read_record_hits(repo, key):
    """`(path, lineno, field, value)` for every head edge line of a tracked `*.md` file naming `key` as a
    whole token: ONE `git grep`, its candidates graded token-wise here."""
    pattern = r"\*\*(%s):\*\*[[:space:]].*%s" % ("|".join(EDGE_FIELDS), derive_ere(key))
    out = run_git(repo, ["grep", "-n", "-I", "-E", "-e", pattern, "--", "*.md"], ok=(0, 1))
    hits = []
    for line in out.splitlines():
        path, _s, rest = line.partition(":")
        num, _s, text = rest.partition(":")
        m = EDGE_LINE_RE.match(text)
        if m and num.isdigit() and check_token(m.group(2), key):
            hits.append((path, int(num), m.group(1), m.group(2)))
    return hits


def read_added_times(repo, paths):
    """`{path: epoch}`, the committer time of the newest commit adding each path, read for every path in
    one `git log --diff-filter=A` (ponytail: one call per ~200 paths, since a Windows argv caps near 32K)."""
    times = {}
    paths = sorted(set(paths))
    for i in range(0, len(paths), 200):
        out = run_git(repo, ["log", "--diff-filter=A", "--format=@%ct", "--name-only", "HEAD", "--", *paths[i:i + 200]],
                      ok=(0, 128))
        stamp = None
        for line in out.splitlines():
            if line.startswith("@"):
                stamp = float(line[1:])
            elif line and stamp is not None and line not in times:
                times[line] = stamp
    return times


def read_record_path(repo, key):
    """The tracked file holding `key`'s record, repo-relative, or None, from ONE git call. An act id's file
    is the act record whose `Act` field names it, since an act record is named by its unit; any other key's
    is `<key>.md` anywhere in the tree, the stem rule `record_causes.check_cause_target` resolves a cause by,
    else a unit's spec `*-spec-<key>.md`."""
    if act_mod.ACT_RE.fullmatch(key):
        out = run_git(repo, ["grep", "-l", "-F", "-e", "- **Act:** %s" % key, "--", "*.md"], ok=(0, 1))
        return (sorted(out.split()) or [None])[0]
    glob = re.sub(r"([*?\[\\])", r"[\1]", key)
    out = run_git(repo, ["ls-files", "-z", "--", ":(glob)**/%s.md" % glob, ":(glob)**/*-spec-%s.md" % glob])
    found = sorted(p for p in out.split("\0") if p)
    named = [p for p in found if p.rsplit("/", 1)[-1] == "%s.md" % key]
    return (named or found or [None])[0]


def read_record_causes(repo, path):
    """`(hop, target)` for each cause `path`'s head names, in order: the act record's `Cause` (the item
    instance key) and `Work-order`, its `Caused-by` (header or typed field), and a spec status tail's
    `closes` and `advances` ids (the ask)."""
    try:
        text = (pathlib.Path(repo) / path).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
    except OSError:
        return []
    fields, causes = {}, []
    for n, line in enumerate(text.split("\n")):
        m = TYPED_FIELD_RE.match(line)
        if m:
            fields.setdefault(m.group(1), m.group(2).strip())
        m = EDGE_LINE_RE.match(line)
        if n < HEAD_LINES and m and m.group(1) == "Caused-by" and not line.lstrip().startswith("- "):
            fields.setdefault("Caused-by", m.group(2).strip())
    for field, hop in (("Cause", "item"), ("Work-order", "work-order"), ("Caused-by", "caused-by")):
        value = fields.get(field, "").partition("·task-sha")[0].strip("` ")
        causes += [(hop, t) for t in value.split() if t and t not in ("none", "withheld")]
    status = STATUS_RE.search(text)
    for part in (status.group(1).split(" · ") if status else ()):
        word, _s, ids = part.strip().partition(" ")
        if word in ("closes", "advances"):
            causes += [("ask", t) for t in re.split(r"[\s,]+", ids) if t]
    return causes


def read_act_fields(repo, path):
    """The typed fields of the act record at `path`, lower-cased keys, as the pending record spells them."""
    try:
        text = (pathlib.Path(repo) / path).read_bytes().decode("utf-8", "replace")
    except OSError:
        return {}
    out = {}
    for line in text.splitlines():
        m = TYPED_FIELD_RE.match(line)
        if m:
            value = m.group(2).strip()
            out.setdefault(m.group(1).lower(), value[len("transcript="):] if value.startswith("transcript=") else value)
    return out


def read_pending_mtime(act, repo):
    """The epoch of the act's pending record file, or None."""
    try:
        return (act_mod.resolve_acts_dir(repo) / ("%s.md" % act)).stat().st_mtime
    except (OSError, ValueError):
        return None


def read_session_act(repo, session):
    """The act whose pending record on this node names `session`, or None: a node-local directory read."""
    try:
        folder = act_mod.resolve_acts_dir(repo)
        names = sorted(p.stem for p in folder.glob("act-*.md"))
    except (OSError, ValueError):
        return None
    for name in names:
        rec = act_mod.read_act(name, repo) or {}
        if rec.get("session") == session:
            return name
    return None


def derive_transcript_cell(repo, pointer, node, here):
    """The transcript row's detail: `not-local: node <x>` where the act ran on another node, else the main
    transcript the `session_glob_py` block finds on this one, or why there is none."""
    if node and node not in ("none", here):
        return "not-local: node %s" % node
    harness, _s, sid = str(pointer or "").partition(":")
    if harness != "claude-code":
        return "no transcript reader for harness %s" % (harness or "none")
    try:
        hits = read_session_hits(sid, resolve_projects_root())
    except ValueError as exc:
        return str(exc)
    if not hits:
        return "no transcript of %s on this node" % sid
    return max(hits, key=lambda p: (p.stat().st_size, p.as_posix())).as_posix()


def read_trace_events(repo, key):
    """Every event naming `key`, or the act it resolves to, as `{t, source, kind, subject, detail}` dicts,
    each source read once (S2); the journal's and the transcript's cells filled by S3's rule."""
    events = []
    is_act = bool(act_mod.ACT_RE.fullmatch(key))
    sha = None
    if not is_act and SHA_RE.fullmatch(key):
        out = run_git(repo, ["rev-parse", "-q", "--verify", "%s^{commit}" % key], ok=(0, 1))
        sha = out.strip() or None
    hits = read_record_hits(repo, key)
    act = key if is_act else None
    commits = bindings.read_commits(repo, ["-1", sha], TRAILERS, run=lambda r, a: run_git(r, a).encode("utf-8")) \
        if sha else []
    if act is None and commits:
        act = next((v for v in commits[0]["trailers"]["Gov-Act"] if act_mod.ACT_RE.fullmatch(v)), None)
    if act is None:
        for path, _n, field, _v in hits:
            if field in ("Session", "Transcript", "Cause"):
                found = read_act_fields(repo, path).get("act", "")
                if act_mod.ACT_RE.fullmatch(found):
                    act = found
                    break
    if act is None and not sha:
        act = read_session_act(repo, key)
    if act and act != key:
        hits += read_record_hits(repo, act)
    pending = act_mod.read_act(act, repo) if act else None
    act_file = next((p for p, _n, f, v in hits if f == "Act" and v.strip("` ") == act), None) if act else None
    act_rec = pending or (read_act_fields(repo, act_file) if act_file else {})
    ids = {i for i in (key, act, act_rec.get("session")) if i and i not in ("pending", "withheld")}
    own = read_record_path(repo, key) if not is_act and not sha else None
    times = read_added_times(repo, [h[0] for h in hits] + ([own] if own else []))
    for path, num, field, value in hits:
        events.append({"t": times.get(path) or (pathlib.Path(repo) / path).stat().st_mtime, "source": "record",
                       "kind": field.lower(), "subject": "%s:%d" % (path, num), "detail": value})
    for hop, target in (read_record_causes(repo, own) if own else []):
        events.append({"t": times.get(own) or (pathlib.Path(repo) / own).stat().st_mtime, "source": "record",
                       "kind": hop, "subject": key, "detail": "%s %s" % (hop, target)})
    if pending:
        events.append({"t": read_pending_mtime(act, repo) or time.time(), "source": "act", "kind": "launch",
                       "subject": act, "detail": "item %s · node %s · state %s" % (
                           pending.get("cause") or "none", pending.get("node") or "none", pending.get("state") or "none")})
    if not sha:
        greps = [x for i in sorted(ids) for x in ("--grep", i)]
        commits = bindings.read_commits(repo, ["--fixed-strings", *greps, "HEAD"], TRAILERS,
                                        run=lambda r, a: run_git(r, a).encode("utf-8"))
        commits = [c for c in commits if ids & set(c["trailers"]["Gov-Act"] + c["trailers"]["Gov-Session"])]
    for c in commits:
        said = ["%s %s" % (k, " ".join(c["trailers"][k])) for k in TRAILERS if c["trailers"][k]]
        events.append({"t": datetime.datetime.fromisoformat(c["date"]).timestamp(), "source": "git", "kind": "commit",
                       "subject": c["sha"][:8], "detail": " · ".join(said) or c["subject"]})
    base = journal.resolve_journal_root(repo)
    found = []
    for name in journal.PRODUCER_FILES:
        for ln in journal.read_journal(base / journal.PRODUCER_FILES[name]).lines:
            f = ln.fields
            if f.get("act") in ids or f.get("session") in ids:
                found.append(f)
    if found:
        days, _note = journal.read_retention(repo)
        cutoff = None if days is None else time.time() - days * journal.DAY_SECONDS
        for f in found:
            t = float(f["t"])
            rest = " · ".join("%s %s" % (k, v) for k, v in f.items() if k not in ("v", "t", "p", "ev", "class", "act", "session"))
            events.append({"t": t, "source": "journal", "kind": f.get("class") or f["ev"],
                           "subject": f.get("act") or f.get("session"),
                           "detail": "pruned" if cutoff is not None and t < cutoff else (rest or "producer %s" % f["p"])})
    pointer = act_rec.get("transcript")
    if pointer and pointer != "withheld":
        node = act_rec.get("node") or "none"
        here = "" if node == "none" else read_fleet_tag(repo)
        t = read_pending_mtime(act, repo) if pending else (times.get(act_file) if act_file else None)
        events.append({"t": t or time.time(), "source": "transcript", "kind": "session",
                       "subject": pointer.partition(":")[2] or pointer,
                       "detail": derive_transcript_cell(repo, pointer, node, here)})
    return events


def read_fleet_tag(repo):
    """This node's fleet tag in `repo`, '' where none answers."""
    import profile as profile_mod  # the kit's own profile.py, HERE leading sys.path
    return profile_mod.resolve_repo_fleet_tag(repo)


def render_trace_row(event):
    """`<utc> · <source> · <kind> · <subject> · <detail>`; ValueError where any cell is empty (S3)."""
    utc = datetime.datetime.fromtimestamp(event["t"], datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") \
        if isinstance(event.get("t"), (int, float)) else ""
    cells = [utc] + [" ".join(str(event.get(k) or "").split()) for k in ("source", "kind", "subject", "detail")]
    for name, cell in zip(("utc", "source", "kind", "subject", "detail"), cells):
        if not cell:
            raise ValueError("trace — refused · a row with an empty %s cell: %r" % (name, event))
    return " · ".join(cells)


def derive_why_chain(repo, key):
    """`(hop, id, source)` per hop from `key` upward (S5): an act id's pending record first, then the file
    `read_record_path` finds; each record's causes are the next hops, depth first, until one names none or
    a key repeats. A key no file and no pending record holds is `("end", id, "no record")`."""
    chain, seen = [], set()

    def scan_causes(hop, key):
        if key in seen:
            return
        seen.add(key)
        pending = act_mod.read_act(key, repo) if act_mod.ACT_RE.fullmatch(key) else None
        path = read_record_path(repo, key)
        if pending is None and path is None:
            chain.append(("end", key, "no record"))
            return
        chain.append((hop, key, " + ".join(s for s in (pending is not None and "pending record", path) if s)))
        causes = [("item", pending.get("cause", "")), ("work-order", pending.get("work-order", "").partition("·task-sha")[0])] \
            if pending else []
        causes += read_record_causes(repo, path) if path else []
        for nxt_hop, target in causes:
            if target and target not in ("none", "withheld"):
                scan_causes(nxt_hop, target)

    scan_causes("key", key)
    return chain


def check_key(key):
    """ValueError naming the rule where `key` is no key."""
    if not isinstance(key, str) or not KEY_RE.fullmatch(key):
        raise ValueError("trace — refused · %r is no key: one token, no leading dash, at most 256 characters" % str(key)[:80])


def run_trace(repo, key):
    """The verb: the rows, the cut line ahead of them, the NOTE where the bound was unread. -> exit."""
    check_key(key)
    rows, note = read_trace_rows(repo)
    if note:
        print("trace — NOTE · %s" % note)
    events = read_trace_events(repo, key)
    if not events:
        print("trace — none · no record names %s" % key)
        return 0
    kept, hidden = derive_timeline(events, rows)
    if hidden:
        print("trace — %d earlier row(s) beyond trace.rows %s" % (hidden, rows))
    lines = [render_trace_row(e) for e in kept]
    for line in lines:
        print(line)
    return 0


def run_why(repo, key):
    """The verb: one `why —` line per hop. -> exit."""
    check_key(key)
    for hop, ident, source in derive_why_chain(repo, key):
        print("why — %s · %s · %s" % (hop, ident, source))
    return 0


# ------------------------------------------------------------------------------------------ the fixture
def run_fixture():
    """AC1 to AC3 over a scratch clone under the host temp directory: `trace: PASS`, exit 0, or one
    `trace: FAIL` line per failure, exit 1. Its names are short, since a long temp path breaks git."""
    import shutil
    import tempfile
    bad = []

    def check(case, ok, got=""):
        print("trace: %s · %s%s" % ("ok" if ok else "FAIL", case, "" if ok else " · %s" % (str(got)[:600],)))
        if not ok:
            bad.append(case)

    for k in [k for k in os.environ if k.startswith(("GIT_", "GOV_"))]:
        del os.environ[k]
    top = pathlib.Path(tempfile.mkdtemp(prefix="tr"))
    repo = top / "r"
    os.environ["CLAUDE_CONFIG_DIR"] = str(top / "cfg")
    sid = {n: "1a2b3c4d-0000-4000-8000-0000000000%02d" % n for n in (1, 2, 3, 4)}
    act_r, act_b, act_m = "act-0123456789ab", "act-0b0b0b0b0b0b", "act-0c0c0c0c0c0c"
    instance = "build.unit@1#0a1b2c3d"

    def run_fixture_git(*argv):
        return subprocess.run(["git", "-C", str(repo), "-c", "user.email=t@e", "-c", "user.name=t", *argv],
                              capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=GIT_BOUND)

    def write_fixture_file(rel, text):
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text(text, encoding="utf-8", newline="\n")

    def run(*argv):
        p = subprocess.run([sys.executable, str(HERE / "trace.py"), *argv], cwd=repo, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=300, stdin=subprocess.DEVNULL)
        return p.returncode, p.stdout.splitlines(), p.stderr

    def check_filled(lines):
        rows = [ln for ln in lines if not ln.startswith("trace — ")]
        return bool(rows) and all(len(r.split(" · ")) >= 5 and all(c.strip() for c in r.split(" · ")) for r in rows)

    try:
        subprocess.run(["git", "init", "-q", "-b", "main", str(repo)], capture_output=True, timeout=GIT_BOUND)
        run_fixture_git("config", "core.autocrlf", "false")
        write_fixture_file(".governance/policy.toml", "[trace]\nrows = 60\n")
        write_fixture_file("memory/builds/tFx/spec/2026-10-26-spec-TOOL-fx-2.md",
            "# TOOL-fx-2 — a unit\n\n**Status:** INPROGRESS · rev-1 · 2026-10-26 · node a · Tier-2 · base 0123abcd · "
            "advances TOOL-fx-1\n")
        for n, (act, node, s) in enumerate(((act_r, "none", sid[1]), (act_b, "b", sid[3])), 1):
            write_fixture_file("memory/builds/tFx/build/2026-10-26-build-TOOL-fx-2-act-%d.md" % n,
                "**Serves:** act TOOL-fx-2\n\n# act %s\n\n- **Act:** %s\n- **Item:** build.unit\n- **Work-order:** "
                "%s·task-sha 7c2a91b04e13\n- **Session:** %s\n- **Node:** %s\n- **Cause:** %s\n- **Transcript:** "
                "transcript=claude-code:%s\n- **Caused-by:** TOOL-fx-2\n" % (act, act, instance, s, node, instance, s))
        run_fixture_git("add", "-A")
        run_fixture_git("commit", "-q", "-m", "fx: the unit and its acts")
        write_fixture_file("work.txt", "the act's change\n")
        run_fixture_git("add", "work.txt")
        run_fixture_git("commit", "-q", "-m", "fx: the act's commit\n\nGov-Act: %s\nGov-Session: %s\nPass: TOOL-fx-2" % (act_r, sid[1]))
        commit = run_fixture_git("rev-parse", "HEAD").stdout.strip()
        act_mod.write_act_pending({"act": act_r, "item": "build.unit", "work-order": "%s·task-sha 7c2a91b04e13" % instance,
                                   "harness": "claude-code", "session": sid[1], "node": "none", "cause": instance,
                                   "epoch": "none", "transcript": "claude-code:%s" % sid[1], "state": "ended"}, repo)
        runtime = journal.resolve_journal_root(repo) / journal.PRODUCER_FILES["runtime"]
        runtime.parent.mkdir(parents=True, exist_ok=True)
        now = time.time()
        lines = [{"v": "1", "t": "%.6f" % (now - 60), "p": "runtime", "ev": "once", "class": "refusal", "act": act_r,
                  "rule": "fx-guard/locked-file"},
                 {"v": "1", "t": "%.6f" % (now - 100 * 86400), "p": "runtime", "ev": "once", "class": "stall",
                  "session": sid[4], "slug": "tFx", "error": "rate_limit"}]
        lines += [{"v": "1", "t": "%.6f" % (now - 75 + i), "p": "runtime", "ev": "once", "class": "refusal",
                   "act": act_m, "rule": "fx/%d" % i} for i in range(75)]
        runtime.write_bytes("".join(journal.render_line(f) + "\n" for f in lines).encode("utf-8"))

        rc, out, err = run("trace", commit)
        check("AC1 the commit's trace names its act and its session", rc == 0 and check_filled(out)
              and any(act_r in ln for ln in out) and any(sid[1] in ln for ln in out), (rc, out, err))
        rc, out, err = run("why", act_r)
        check("AC1 the refusal's why chain reaches the act's item and its unit, and the unit's ask",
              rc == 0 and "why — key · %s · pending record + " % act_r in "\n".join(out)
              and any(ln.startswith("why — end · %s · no record" % instance) for ln in out)
              and any(ln.startswith("why — caused-by · TOOL-fx-2 · ") for ln in out)
              and out[-1:] == ["why — end · TOOL-fx-1 · no record"], (rc, out, err))
        rc, out, err = run("trace", act_b)
        check("AC1 the other node's transcript row reads not-local: node b", rc == 0 and check_filled(out)
              and any(" · transcript · session · " in ln and ln.endswith("not-local: node b") for ln in out), (rc, out, err))
        rc, out, err = run("trace", sid[4])
        check("AC1 the old stall row reads pruned", rc == 0 and check_filled(out)
              and any(" · journal · stall · " in ln and ln.endswith(" · pruned") for ln in out), (rc, out, err))
        rc, out, err = run("trace", act_m)
        rows = [ln for ln in out if not ln.startswith("trace — ")]
        check("AC2 trace.rows 60 over 75 events prints 60 rows and says the cut",
              rc == 0 and len(rows) == 60 and "trace — 15 earlier row(s) beyond trace.rows 60" in out
              and rows[-1].endswith("rule fx/74"), (rc, len(rows), out[:2], err))
        write_fixture_file(".governance/policy.toml", "[trace]\nrows = \"all\"\n")
        run_fixture_git("commit", "-q", "-am", "fx: every row")
        rc, out, err = run("trace", act_m)
        rows = [ln for ln in out if not ln.startswith("trace — ")]
        check("AC2 trace.rows all prints all 75", rc == 0 and len(rows) == 75 and not any("earlier row" in ln for ln in out),
              (rc, len(rows), out[:2], err))
        rc, out, err = run("trace", "--no-such")
        check("a key with a leading dash is refused, never an option", rc == 2, (rc, out, err))

        # AC3: the stall recorder writes its stall through the journal writer, and no sidecar.
        unattended = journal.resolve_kit_dir("unattended", "stall-recorder.js", HERE)
        write_fixture_file(".unattended.conf", "MEMORY_ROOT=memory\n")
        write_fixture_file("memory/builds/tFx/RUN.md", "# tFx\n\n## Run facts\nwitness: abc\nphase: BUILDING\nsession: %s\n\n## Parked\n" % sid[2])
        node = shutil.which("node")
        if node is None:
            check("AC3 node runs the stall recorder", False, "no node on PATH")
        else:
            import json as _json
            payload = _json.dumps({"session_id": sid[2], "hook_event_name": "StopFailure", "cwd": repo.as_posix(),
                                   "error": "rate_limit"})
            p = subprocess.run([node, str(unattended / "stall-recorder.js")], input=payload, capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=120)
            stall = [ln.fields for ln in journal.read_journal(runtime).lines
                     if ln.fields.get("class") == "stall" and ln.fields.get("session") == sid[2]]
            git_dir = pathlib.Path(run_fixture_git("rev-parse", "--absolute-git-dir").stdout.strip())
            sidecar = git_dir / "unattended" / "stall.tFx.log"
            check("AC3 the stall is one class=stall runtime line keyed session=, and no sidecar is written",
                  p.returncode == 0 and len(stall) == 1 and stall[0].get("slug") == "tFx"
                  and stall[0].get("error") == "rate_limit" and not sidecar.exists(), (p.returncode, p.stderr, stall))
    finally:
        bindings.remove_tree(top)
    print("trace: %s" % ("PASS" if not bad else "FAIL (%d)" % len(bad)))
    return 1 if bad else 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    if argv == ["--fixture"]:
        return run_fixture()
    if len(argv) != 2 or argv[0] not in ("trace", "why"):
        print("usage: python trace.py trace <key> | why <key> | --fixture", file=sys.stderr)
        return 2
    try:
        top = run_git(".", ["rev-parse", "--show-toplevel"]).strip()
        return (run_trace if argv[0] == "trace" else run_why)(top, argv[1])
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        print(str(exc) if str(exc).startswith(("trace —", "why —")) else "trace — refused · %s" % exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
