#!/usr/bin/env python3
"""lifecycle.py — the owner's lifecycle requests (TOOL-dWellOiledMachine-3): pause, resume, withdraw, supersede,
attend and unattend through one guarded command.

    python lifecycle.py pause|resume|withdraw <slug>
    python lifecycle.py supersede <slug> --by <slug>
    python lifecycle.py attend <slug> [--value <attendance value> | --confirm <item tag> [--confirm <item tag> ...]]
    python lifecycle.py unattend <slug>
    python lifecycle.py attendance --build <slug> [--cached]                  # the attendance value in force, one word
    python lifecycle.py attendance --build <slug> --since <mark> [--wait | --cached]  # the owner's newest record past it
    python lifecycle.py attendance --build <slug> --tip                       # where his records stand on the remote
    python lifecycle.py attendance --build <slug> --confirms [--cached]       # that value, then the owner's confirmations
    python lifecycle.py attendance --build <slug> --adds <member> [--cached]  # exit 0 where that value adds it, else 1
    python lifecycle.py requests <slug>               # each request on the build's life ref, newest first
    python lifecycle.py witness <slug> <item tag>     # item.life.request or item.life.close: exit 0 witnessed, 1 not

Each form takes `--repo <path>` too, the repository it works in, entered before anything reads the working directory,
so a printed line runs from any folder (TOOL-aProppedDoor-3).

THE PROOF. Every verb but the three reads runs `profile.check_terminal_proof` first; without it the command prints
`life — proposal · <the record it would write>` and exits 2, writing nothing. `supersede` needs `--by`, a build
folder that exists, and is refused before the proof without it.

THE REQUEST, `record-kind.lifecycle-request`: one commit per request on `refs/gov/life/<slug>`, built by
`build_gov_commit` on the tip read and written by `write_gov_ref`'s compare-and-swap, both reached by sourcing the
unattended driver as `waits.py` does. Its message is the header `gov-life <slug>/<id>`, a blank line and the keys
`id` (the first 12 hex of SHA-256 over verb, slug, session and the request's UTC second), `verb`, `build`, `by` (`-`
but for a supersession), `session`, `fleet-tag` and `requested-utc`. `read_life_requests` is its one reader.

THE MAPPING, `apply_request`, one step list per verb, each step printing `life — <item tag> · <slug> · <outcome>`:
- `pause`: `flow.wait-ceiling` read by `policy.py get` first, its refusal `life — refused · flow.wait-ceiling ·
  <reason>`; then, where the build has a run-state file not already HELD, `unattended.sh --hold <slug> --code
  host-owner-action --until owner --reason <id> --keepalive-unreachable <this node's fleet tag>`, the tag
  `profile.resolve_repo_fleet_tag`'s, else the driver's, its refusal `life — refused · <slug> · <its line>` with
  no B19 and no wait written; B19 through `loop_transition.py record --item item.life.request --outcome pause`;
  then the `pause` wait, `waits.declare_wait("pause", <id>, <slug>, on=refs/gov/life/<slug>, seconds=<ceiling> ×
  3600, outcome="pause-ceiling")`. On a build already `paused` the pause answers the open `owner-write` item
  `stay-paused` and declares a fresh wait.
- `resume`: the open `owner-write` item answered `resume`; a HELD run left held, its line naming `--resume <slug>
  --keepalive-id <id>` for the session that will drive it, since that resume is a take-over an owner's terminal,
  holding no keepalive, cannot make (the driver's check 59); B20 with `--fact prior=<the state the pause left>`. The request's commit moves the pause wait's `on` ref, so the
  next sweep reads it woken.
- `withdraw`, `supersede`: the open item answered `withdraw`; `unattended.sh --abort <slug> --code
  repo-state-out-of-mandate --reason <verb> <id>` where the run-state file's run is not ended; the build lease,
  which the abort releases, taken again where it reads absent or `released`, since `--quiesce` and `--unlease`
  admit only its holder or an owner's terminal; then the close, in flow-steps' `[lifecycle]` order: `life.quiesce` (`--quiesce <slug> --request <id>`, its exit 3 printed `life —
  waiting · <n> unit lease(s)`, exit 3); `life.notify` (`owner_items.notify_dependents`); `item.life.snapshot`
  (`manifest-check.sh --card --follow --build <slug> --to <state> --terminal`, its witness the newest `card` record
  naming the state, printed `snapshot — <slug> · <state> · <record>`, a follow writing none exit 2 before any
  unlease); `life.unlease` (`--unlease <slug>`); and `item.life.close`, T4 or T5 through `loop_transition.py
  record --fact pushed=no`. Every step is skipped where its witness stands, so a re-run finishes a half-done close.
  What a driver verb stages in the build folder is committed `life(<slug>): <verb> · <id>` before the next step,
  since the card's snapshot and the transition writer each refuse a staged index.

A BUILD NO LEASE HOLDS: where `--claims` reads its build lease absent, `released`, `landed` or `withdrawn`, the
command declares an `owner-request` wait keyed by the request id on `refs/gov/life/<slug>`, writes the request,
prints `life — requested · <slug> · <verb> · <id>` and applies nothing. The node tick's sweep wakes the wait and
runs `wake_request` under the wait's cadence lease, which applies the request as above; a close still waiting on a unit holder releases it again and declares a fresh `owner-request` wait, keyed
`<id>.<UTC second>`, on `refs/gov/mail/<slug>/`, so the holder's ack wakes it. A request
whose read, step or fresh wait did not complete is not over: the next sweep runs it again. One that no later try can apply is, on a
line that says so: a request the life ref does not hold, a verb no step list applies, and a pause or a resume the owner has followed
with a newer request, which a late retry would undo.

THE ATTENDANCE OVERRIDE, `record-kind.attendance-override`: `attend` and `unattend` write one commit on
`refs/gov/attendance`, its header `gov-attendance <build>` and keys `value` (`--value`, else `announce`, for
`attend`; `unattended` for `unattend`), `scope` (`attendance.scope`, read by `policy.py get` at the write, its
refusal refusing it), `build`, `session`, `fleet-tag` and `written-utc`. `resolve_attendance` answers the newest
override in force: a `session` one while its session is the asking one and its build the asked one, a `build` one
for its build, a `repository` one always; else `policy.py get attendance`. Under `attendance.scope` `session` a
terminal has no session to name, so its record would never be in force: `write_attendance` refuses it.

THE OWNER'S RECORD AS A RELEASE (TOOL-aProppedDoor-3). `attendance --since <mark>` answers the newest record of the
build past the mark, whatever its scope, an `unattend` included: exit 0 and its value, 1 where there is none, 2 where
the remote gave no answer. The mark is what `attendance --tip` printed at the hold, the commit the attendance ref
stood at on the remote or `none`, and the ref's own order then decides: a record that commit already held is no
answer, whatever clock stamped it. A ref rewritten since, one that does not descend from the mark, orders nothing and
is refused, exit 2. A UTC instant is a mark too, compared with the stamp of the clock that wrote the record, which
orders the two events only as well as the two clocks agree. `--wait` repeats that read until it finds one: this
clone's cached ref every WAIT_LOOK_S seconds, a fetch every WAIT_FETCH_S, a failed one said once and the wait going on,
exit 1 past `flow.wait-ceiling`. A refused mark is waited out only while the last fetch failed: behind one that answered
no later record can meet it, so refused at two looks running it ends the wait, exit 2, which wakes the session; one
look alone can be git's own failure. `--cached` fetches nothing. `attend --confirm <tag>` writes the value in force
again with two more keys, `confirms`, the tags, and `at`, HEAD of the repository; a tag `breakpoints.py list` does not
name held for the attendance is refused first. `--confirms` prints each as `confirm · <tag> · <at> · <record>`, newest
first. An older kit ignores both keys.

Exit 0 done; 1 a witness not standing or a lost compare-and-swap; 2 a refusal, printed on one line; 3 waiting.

WHAT IT DOES NOT CHECK: the build's stage beyond the transition trailers on HEAD's history (a move recorded under a
set without `trailer` is read only by `check_life_witness`, from its record), a build with none reading
`planning`; that a `build` override's build is still open; why a driver verb refused, whose line it prints; and
whether a confirmation belongs to the run it is read for, which the loop kit's breakpoints judge by its `at`.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import pathlib
import re
import subprocess
import sys
import time
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hosts  # noqa: E402  the kit's bash rule
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import owner_items  # noqa: E402  the driver's verbs, the policy reads, notify_dependents and the item answer
import profile  # noqa: E402  the kit's own module, which shadows the stdlib's from HERE: the proof, the fleet tag
import waits  # noqa: E402  declare_wait, the sourced driver and the ref writer's script

SAY = "life"
VERBS = ("pause", "resume", "withdraw", "supersede", "attend", "unattend")
CLOSES = {"withdraw": "withdrawn", "supersede": "superseded"}
LIFE_NS = "refs/gov/life"
ATTENDANCE_REF = "refs/gov/attendance"
LIFE_KEYS = ("id", "verb", "build", "by", "session", "fleet-tag", "requested-utc")
ATTENDANCE_KEYS = ("value", "scope", "build", "session", "fleet-tag", "written-utc")
#: The two keys a confirmation adds, each absent from a record that confirms nothing.
CONFIRM_KEYS = ("confirms", "at")
SCOPES = ("session", "build", "repository")
#: What `--tip` prints and `--since` takes: a commit of the attendance ref, or the word for a ref that holds none.
MARK_RE, NO_TIP = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}"), "none"
#: How often `--wait` reads this clone's cached ref, and how often it fetches for a record written on another node.
WAIT_LOOK_S, WAIT_FETCH_S = 15, 300
#: The halt code an owner's close ends the run under: the build left the mandate the run held.
CLOSE_HALT = "repo-state-out-of-mandate"
REQUEST_ITEM, CLOSE_ITEM = "item.life.request", "item.life.close"
#: The kickoff engine, an optional sibling found as the loop kit's transition writer finds it.
KICKOFF_HOME, KICKOFF_ENGINE = "session-kickoff", "manifest-check.sh"
#: The bound on one driver verb, one loop move or one card follow, each holding bounded reads of the remote.
VERB_TIMEOUT_S = 600
TRAILER_RE = re.compile(r"^(\S+) -> (\S+) · build=(\S+) · item=(\S+)")


class Refused(Exception):
    """A refusal, printed as one `life — refused · <why>` line, exit 2."""


def print_step(tag, slug, outcome):
    print(f"{SAY} — {tag} · {slug} · {outcome}", flush=True)


def read_memory_root(repo):
    """The memory root `.memory-tree.conf` declares in `repo`, `memory` where it declares none."""
    try:
        text = (pathlib.Path(repo) / ".memory-tree.conf").read_text(encoding="utf-8")
    except OSError:
        return "memory"
    m = re.search(r"^MEMORY_ROOT=[\"']?([^\"'\s]+)", text, re.M)
    return m[1] if m else "memory"


def check_build_folder(repo, slug, flag="the build"):
    """Refused unless `slug` is a plain ref segment naming a build folder in `repo`."""
    if not (slug and waits.SEGMENT_RE.fullmatch(slug)):
        raise Refused(f"{flag} {slug!r} is no build-folder name")
    if not (pathlib.Path(repo) / read_memory_root(repo) / "builds" / slug).is_dir():
        raise Refused(f"{flag} {slug} names no build folder under {read_memory_root(repo)}/builds/")


def derive_request_id(verb, slug, session, utc):
    return hashlib.sha256(f"{verb} {slug} {session} {utc}".encode("utf-8")).hexdigest()[:12]


def render_record(head, keys, fields):
    return head + "\n\n" + "\n".join(f"{k}: {fields[k]}" for k in keys)


def parse_record(text, head_re, keys, optional=()):
    """The keys of one gov record whose first line matches `head_re`, or None where one of `keys` is missing."""
    lines = text.replace("\r", "").strip("\n").split("\n")
    if not lines or not re.fullmatch(head_re, lines[0]):
        return None
    fields = {}
    for ln in lines[1:]:
        k, sep, v = ln.partition(": ")
        if sep and k in (*keys, *optional) and k not in fields:
            fields[k] = v
    return fields if all(k in fields for k in keys) else None


def read_node_tag(repo, slug=""):
    """This node's fleet tag after one fetch of the build's life ref and the attendance ref into the cache."""
    specs = [f"+{ATTENDANCE_REF}*:{waits.CACHE_NS}attendance*"]
    if slug:
        specs.insert(0, waits.derive_on_refspec(f"{LIFE_NS}/{slug}"))
    return waits.read_node(repo, specs, slug=slug)


def resolve_node_tag(repo, driver_tag):
    """This node's fleet tag: `profile.resolve_repo_fleet_tag`'s, else the driver's; Refused where neither answers."""
    tag = profile.resolve_repo_fleet_tag(repo) or ("" if driver_tag == "-" else driver_tag)
    if not tag:
        raise Refused("this node answers no fleet tag, so the request cannot name its node")
    return tag


def read_gov_commits(repo, ref, count=("-n", "256")):
    """(commit, message) of each first-parent commit of the cached `ref`, newest first; [] where none is cached.
    `count` is git's own bound on them, `()` for the whole ref."""
    out = waits.run_git(repo, "log", "--first-parent", "--format=%H%x1f%B%x1e", *count,
                        waits.CACHE_NS + ref[len("refs/gov/"):], "--")
    rows = []
    for row in out.split("\x1e"):
        sha, sep, body = row.lstrip("\n").partition("\x1f")
        if sep:
            rows.append((sha, body))
    return rows


def read_life_requests(slug, repo=None, fetch=True):
    """S2's one reader: each request on `refs/gov/life/<slug>`, newest first, its keys and `commit`."""
    repo = repo or os.getcwd()
    if fetch:
        read_node_tag(repo, slug)
    out = []
    for sha, body in read_gov_commits(repo, f"{LIFE_NS}/{slug}"):
        fields = parse_record(body, rf"gov-life {re.escape(slug)}/[0-9a-f]{{12}}", LIFE_KEYS)
        if fields and fields["build"] == slug:
            out.append({**fields, "commit": sha})
    return out


def write_gov_record(repo, ref, tip, message):
    """(exit, why) of one commit written at `ref` over `tip` through the driver's ref writer."""
    rc, out = waits.run_sourced_driver(repo, waits.WRITE_SH, ref, tip, message)
    lines = out.split("\n")
    return rc, (lines[-2] if len(lines) >= 2 else "") or f"exit {rc}"


def read_cached_tip(repo, ref):
    return waits.run_git(repo, "rev-parse", "--verify", "-q", waits.CACHE_NS + ref[len("refs/gov/"):]).strip()


def write_life_request(repo, req):
    """S2: the request committed on its build's life ref -> the exit."""
    ref = f"{LIFE_NS}/{req['build']}"
    rc, why = write_gov_record(repo, ref, read_cached_tip(repo, ref),
                               render_record(f"gov-life {req['build']}/{req['id']}", LIFE_KEYS, req))
    if rc != 0:
        print(f"{SAY} — {'lost' if rc == 1 else 'not written'} · {ref} · {why}")
        return 1 if rc == 1 else 2
    print_step("life.request", req["build"], f"{req['verb']} · {req['id']}")
    return 0


# ------------------------------------------------------------------------------------------ the reads
def read_build_lease(repo):
    """`--claims`: {tail: status} of every claim and lease on the remote; Refused where it does not read."""
    rc, out = owner_items.run_driver(repo, "--claims")
    if rc != 0:
        raise Refused(f"--claims exited {rc} · {owner_items.read_last_line(out)}")
    return {c[0]: c[2] for c in (ln.split("\t") for ln in out.split("\n")) if len(c) >= 3}


def read_build_moves(repo, slug):
    """The build's recorded moves on HEAD's history, newest first, each (from, to, item), from the transition
    trailers."""
    out = waits.run_git(repo, "log", "-n", "2000", "--format=%(trailers:key=Gov-Transition,valueonly)%x1e",
                        "--fixed-strings", f"--grep=build={slug}")
    moves = []
    for block in out.split("\x1e"):
        for ln in block.strip("\n").split("\n"):
            m = TRAILER_RE.match(ln.strip())
            if m and m[3] == slug:
                moves.append((m[1], m[2], m[4]))
    return moves


def read_build_state(repo, slug):
    moves = read_build_moves(repo, slug)
    return moves[0][1] if moves else "planning"


def read_run_state(repo, slug):
    """(the run-state file's repo-relative path, its `phase`), or (None, None) where the build has none."""
    rel = f"{read_memory_root(repo)}/builds/{slug}/RUN.md"
    try:
        text = (pathlib.Path(repo) / rel).read_text(encoding="utf-8")
    except OSError:
        return None, None
    m = re.search(r"^phase: (\S+)", text, re.M)
    return rel, (m[1] if m else "")


def read_card_record(repo, slug):
    """(path, its Step) of the build's newest `card` record, or (None, None)."""
    folder = pathlib.Path(repo) / read_memory_root(repo) / "builds" / slug / "build"
    best, path = -1, None
    for p in folder.glob("*-card-*.md") if folder.is_dir() else ():
        m = re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}-build-.+-card-([0-9]+)\.md", p.name)
        if m and int(m[1]) > best:
            best, path = int(m[1]), p
    if path is None:
        return None, None
    m = re.search(r"^- \*\*Step:\*\* (\S+)", path.read_text(encoding="utf-8"), re.M)
    return path, (m[1] if m else None)


def check_quiesced(repo, slug, rid):
    """Whether a `quiesce` record of the build names this request."""
    folder = pathlib.Path(repo) / read_memory_root(repo) / "builds" / slug / "build"
    return any(re.search(rf"^(?:- )?\*\*Request:\*\* {rid}\s*$", p.read_text(encoding="utf-8"), re.M)
               for p in (folder.glob("*-quiesce-*.md") if folder.is_dir() else ()))


def check_close_recorded(repo, slug, state):
    """Whether a move into `state` on item.life.close is recorded: its trailer, else its transition record."""
    if any(to == state and item == CLOSE_ITEM for _f, to, item in read_build_moves(repo, slug)):
        return True
    folder = pathlib.Path(repo) / read_memory_root(repo) / "builds" / slug / "build"
    for p in folder.glob("*-transition-*.md") if folder.is_dir() else ():
        text = p.read_text(encoding="utf-8")
        if re.search(rf"\*\*To:\*\* {state}\s*$", text, re.M) and re.search(rf"\*\*Item:\*\* {CLOSE_ITEM}\s*$", text, re.M):
            return True
    return False


def check_life_witness(slug, item, repo=None):
    """S9, the two stand-ins' witness reader: `item.life.request` stands where the build's life ref holds a request;
    `item.life.close` where a move into `withdrawn` or `superseded` is recorded and no lease of the build is live,
    its build lease `withdrawn` and each unit lease `withdrawn` or `landed`."""
    repo = repo or os.getcwd()
    if item == REQUEST_ITEM:
        return bool(read_life_requests(slug, repo))
    if item != CLOSE_ITEM:
        raise Refused(f"the item {item!r} is neither {REQUEST_ITEM} nor {CLOSE_ITEM}")
    if not any(check_close_recorded(repo, slug, s) for s in CLOSES.values()):
        return False
    claims = read_build_lease(repo)
    units = [st for tail, st in claims.items() if tail.startswith(f"{slug}/unit/")]
    return claims.get(slug) == "withdrawn" and all(st in ("withdrawn", "landed") for st in units)


def read_wait_seconds(repo):
    """`flow.wait-ceiling` in whole seconds; Refused naming `get`'s refusal."""
    hours, why = owner_items.read_policy_value("flow.wait-ceiling", repo)
    if hours is None:
        raise Refused(f"flow.wait-ceiling · {why}")
    try:
        return max(1, int(round(float(hours) * 3600)))
    except ValueError:
        raise Refused(f"flow.wait-ceiling · {hours!r} is no number of hours") from None


# ------------------------------------------------------------------------------------------ the steps
def run_step(repo, slug, home, anchor, argv):
    """(exit, last line) of one kit verb run in `repo`, its line printed as the step's outcome where it fails."""
    rc, out, err = owner_items.run_kit_verb(home, anchor, argv, repo, timeout=VERB_TIMEOUT_S)
    failed = re.findall(r"^UNATTENDED check \S+ FAILED — .*$", out + err, re.M)   # the driver's refusal line
    line = failed[-1] if rc not in (0, 3) and failed else owner_items.read_last_line(out + "\n" + err)
    if rc not in (0, 3):
        print("".join(f"  {ln}\n" for ln in (out + err).split("\n") if ln.strip()), end="")   # the verb's own say
        print(f"{SAY} — refused · {slug} · {line}", flush=True)
    return rc, line


def write_life_commit(repo, slug, verb, rid):
    """What a driver verb staged in the build folder, committed, since the next step refuses a staged index."""
    folder = f"{read_memory_root(repo)}/builds/{slug}/"
    p = subprocess.run(["git", "diff", "--cached", "--quiet", "--", folder], cwd=str(repo), timeout=120,
                       stdin=subprocess.DEVNULL, capture_output=True)
    if p.returncode == 0:
        return
    p = subprocess.run(["git", "commit", "-q", "-m", f"life({slug}): {verb} · {rid}", "--", folder], cwd=str(repo),
                       capture_output=True, encoding="utf-8", errors="replace", timeout=300, stdin=subprocess.DEVNULL)
    if p.returncode != 0:
        raise Refused(f"the build folder's staged records were not committed: {owner_items.read_last_line(p.stderr + p.stdout)}")


def run_loop_move(repo, slug, item, outcome, facts=()):
    """One move recorded by `loop_transition.py record` -> the exit, its step line printed."""
    state = read_build_state(repo, slug)
    argv = ["record", "--build", slug, "--from", state, "--item", item, "--outcome", outcome, "--witness", "HEAD"]
    for f in facts:
        argv += ["--fact", f]
    rc, line = run_step(repo, slug, "loop", "loop_transition.py", argv)
    if rc == 0:
        print_step(item, slug, outcome)
    return rc


def write_owner_answer(repo, slug, option):
    """The open `owner-write` item of the build's pause, answered `option` as the owner's own (S4, §8 F2)."""
    try:
        rows = [r for r in owner_items.read_item_rows(repo) if r[3] in ("open", "expired")
                and r[6].startswith(f"{owner_items.SAY} owner-write {slug} ")]
    except owner_items.Refused as exc:
        print(f"{SAY} — item unread · {slug} · {exc}")
        return
    for row in rows:
        try:
            owner_items.run_answer(row[0], option, repo)
        except owner_items.Refused as exc:
            print(f"{owner_items.SAY} — refused · {exc}")


def write_pause_wait(repo, req, seconds):
    rc = waits.declare_wait("pause", req["id"], req["build"], f"{LIFE_NS}/{req['build']}", seconds,
                            outcome="pause-ceiling", repo=repo)
    if rc == 0:
        print_step("wait", req["build"], f"pause · {req['id']}")
    return rc


def run_pause(repo, req):
    slug = req["build"]
    try:
        seconds = read_wait_seconds(repo)
    except Refused as exc:
        print(f"{SAY} — refused · {exc}")
        return 2
    if read_build_state(repo, slug) == "paused":
        write_owner_answer(repo, slug, "stay-paused")
        return write_pause_wait(repo, req, seconds)
    rel, phase = read_run_state(repo, slug)
    if rel and phase not in ("HELD", "ABORTED", "LANDED"):
        rc, _line = run_step(repo, slug, "unattended", "unattended.sh",
                             ["--hold", slug, "--code", "host-owner-action", "--until", "owner", "--reason", req["id"],
                              "--keepalive-unreachable", req["fleet-tag"]])
        if rc != 0:
            return 2
        write_life_commit(repo, slug, "pause", req["id"])
        print_step("run.hold", slug, "held")
    if run_loop_move(repo, slug, REQUEST_ITEM, "pause") != 0:
        return 2
    return write_pause_wait(repo, req, seconds)


def run_resume(repo, req):
    slug = req["build"]
    write_owner_answer(repo, slug, "resume")
    rel, phase = read_run_state(repo, slug)
    if rel and phase == "HELD":
        # ponytail: `--resume` of a HELD run is a take-over that needs the new driver's `--keepalive-id`
        # (check 59), and an owner's terminal holds no keepalive, so the hold `--until owner` is left for the
        # session that will drive it; this request only releases the build's loop state
        print_step("run.resume", slug, f"held · its driver resumes it with --resume {slug} --keepalive-id <id>")
    moves = read_build_moves(repo, slug)
    if not moves or moves[0][1] != "paused":
        print_step(REQUEST_ITEM, slug, "resume · not paused")
        return 0
    return 0 if run_loop_move(repo, slug, REQUEST_ITEM, "resume", [f"prior={moves[0][0]}"]) == 0 else 2


def run_snapshot(repo, slug, state):
    """S6: the card's terminal snapshot -> the exit; its witness the newest card record naming `state`."""
    path, step = read_card_record(repo, slug)
    if step != state:
        engine = resolve_kickoff_engine(repo)
        try:
            p = subprocess.run([hosts.resolve_bash(engine.as_posix()), engine.as_posix(), "--card", "--follow",
                                "--build", slug, "--to", state, "--terminal"], cwd=str(repo), capture_output=True,
                               encoding="utf-8", errors="replace", timeout=VERB_TIMEOUT_S, stdin=subprocess.DEVNULL,
                               env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
            said = owner_items.read_last_line(p.stdout + p.stderr)
        except (OSError, LookupError, subprocess.TimeoutExpired) as exc:
            said = f"the follow did not answer: {exc}"
        path, step = read_card_record(repo, slug)
        if step != state:
            print(f"snapshot — not written · {slug} · {state} · {said}")
            return 2
    print(f"snapshot — {slug} · {state} · {pathlib.Path(os.path.relpath(path, repo)).as_posix()}")  # gov:one-root — the path is a glob under this repository
    return 0


def resolve_kickoff_engine(repo):
    """The kickoff engine: through the inline kit resolver from this kit, else the ONE tracked file of that name in
    `repo`, since gov homes that kit where no probe walks. Refused where neither answers."""
    try:
        return launch.resolve_kit_dir(KICKOFF_HOME, KICKOFF_ENGINE, HERE) / KICKOFF_ENGINE
    except LookupError:
        pass
    hits = [ln for ln in waits.run_git(repo, "ls-files", "--", KICKOFF_ENGINE, "*/" + KICKOFF_ENGINE).split("\n") if ln]
    if len(hits) == 1 and (pathlib.Path(repo) / hits[0]).is_file():
        return pathlib.Path(repo).absolute() / hits[0]
    raise Refused(f"no kickoff engine {KICKOFF_ENGINE} resolves, so no card snapshot can be written")


def run_close(repo, req):
    """S5: the close program of a withdrawal or a supersession -> 0 closed, 2 refused, 3 waiting."""
    slug, verb, rid = req["build"], req["verb"], req["id"]
    state = CLOSES[verb]
    if check_close_recorded(repo, slug, state):
        print_step(CLOSE_ITEM, slug, f"{state} · already recorded")
        return 0
    write_owner_answer(repo, slug, "withdraw")
    unleased = read_build_lease(repo).get(slug) == "withdrawn"
    if not unleased:
        rel, phase = read_run_state(repo, slug)
        if rel and phase not in ("ABORTED", "LANDED"):
            rc, _line = run_step(repo, slug, "unattended", "unattended.sh",
                                 ["--abort", slug, "--code", CLOSE_HALT, "--reason", f"{verb} {rid}"])
            if rc != 0:
                return 2
            write_life_commit(repo, slug, verb, rid)
            print_step("run.abort", slug, "aborted")
        # the abort releases the build lease, and a build no lease holds is closed by the wake: the close's verbs
        # admit only its holder, so the lease is taken again before them
        if read_build_lease(repo).get(slug, "absent") in ("absent", "released"):
            rc, out = owner_items.run_driver(repo, "--lease", "acquire", "build", slug)
            if rc != 0:
                print(f"{SAY} — refused · {slug} · {owner_items.read_last_line(out)}")
                return 2
        if not check_quiesced(repo, slug, rid):
            rc, line = run_step(repo, slug, "unattended", "unattended.sh",
                                ["--quiesce", slug, "--request", rid])
            if rc == 3:
                m = re.search(r"([0-9]+) unit lease", line)
                print(f"{SAY} — waiting · {m[1] if m else '?'} unit lease(s)")
                return 3
            if rc != 0:
                return 2
            write_life_commit(repo, slug, verb, rid)
        print_step("life.quiesce", slug, "done")
        try:
            rc = owner_items.notify_dependents(slug, state, req["by"] if req["by"] != "-" else None)
        except owner_items.Refused as exc:
            print(f"{SAY} — refused · {slug} · {exc}")
            return 2
        if rc != 0:
            return 2
        print_step("life.notify", slug, state)
        if run_snapshot(repo, slug, state) != 0:
            return 2
        print_step("item.life.snapshot", slug, state)
        rc, _line = run_step(repo, slug, "unattended", "unattended.sh", ["--unlease", slug])
        if rc != 0:
            return 2
        write_life_commit(repo, slug, verb, rid)
        print_step("life.unlease", slug, "withdrawn")
    return 0 if run_loop_move(repo, slug, CLOSE_ITEM, state, ["pushed=no"]) == 0 else 2


class Unappliable(Refused):
    """A request that no later try can apply, so its wake ends on it."""


def apply_request(req, repo=None):
    """S3: one request applied by its verb's step list -> 0 done, 2 refused, 3 waiting."""
    repo = repo or os.getcwd()
    if req["verb"] == "pause":
        return run_pause(repo, req)
    if req["verb"] == "resume":
        return run_resume(repo, req)
    if req["verb"] in CLOSES:
        return run_close(repo, req)
    raise Unappliable(f"the request {req['id']} names the verb {req['verb']!r}, which no step list applies")


def wake_request(wait):
    """S7, `WAIT_KINDS["owner-request"]`'s wake, run by the sweep in the clone under the wait's cadence lease: the
    request the wait names applied. A close still waiting releases the build lease it took and declares a fresh
    owner-request wait on the build's mail prefix -> whether the request is over here: applied, waiting on that fresh wait, or
    `Unappliable`. False where a read or a write did not complete, or a step refused, which the next sweep tries again."""
    repo, slug = os.getcwd(), wait["build"]
    rid = wait["record"].split(".")[0]
    try:
        held = read_life_requests(slug, repo)
        at = next((n for n, r in enumerate(held) if r["id"] == rid), None)
        if at is None:
            raise Unappliable(f"no request {rid} is on {LIFE_NS}/{slug}")
        req = held[at]
        if at and req["verb"] not in CLOSES:
            raise Unappliable(f"the request {rid} to {req['verb']} is overtaken by {held[0]['verb']} · {held[0]['id']}")
        rc = apply_request(req, repo)
        if rc == 3:
            owner_items.run_driver(repo, "--lease", "release", "build", slug)
            rc = waits.declare_wait("owner-request", f"{rid}.{int(time.time())}", slug, f"refs/gov/mail/{slug}/",
                                    read_wait_seconds(repo), repo=repo)
        return rc == 0
    except (Refused, waits.Refused, owner_items.Refused) as exc:
        print(f"{SAY} — refused · {slug} · {exc}")
        return isinstance(exc, Unappliable)


# ------------------------------------------------------------------------------------------ the attendance
def read_attendance_values(repo):
    row = owner_items.read_policy_row("attendance", repo)
    if row is None:
        raise Refused("attendance · its catalogue row did not read")
    return list(row.get("allowed") or [])


def read_overrides(repo):
    """Each attendance override on the cached `refs/gov/attendance`, newest first, with its `commit`. The whole ref,
    since the confirmations written after an override would push it out of any count."""
    out = []
    for sha, body in read_gov_commits(repo, ATTENDANCE_REF, count=()):
        fields = parse_record(body, r"gov-attendance \S+", ATTENDANCE_KEYS, CONFIRM_KEYS)
        if fields and fields["scope"] in SCOPES:
            out.append({**fields, "commit": sha})
    return out


def read_owner_records(repo, build, since=""):
    """The owner's cached records of `build`, newest first, whatever their scope: those past the mark `since`. A commit
    of the attendance ref or `none` is ordered by the ref, an instant by the record's stamp, '' admits all. Refused
    where the cached ref does not descend from the marked commit, which it does not where this clone lacks that commit or
    the ref was rewritten, since every record would then read as past it."""
    rows = [o for o in read_overrides(repo) if o["build"] == build]
    if MARK_RE.fullmatch(since):
        ref = waits.CACHE_NS + ATTENDANCE_REF[len("refs/gov/"):]
        if waits.run_git(repo, "merge-base", since, ref).strip() != since:
            raise Refused(f"the attendance ref here does not descend from {since}, where it stood at the hold, so its order "
                          f"answers nothing: this clone has not fetched it, or the ref was rewritten. For a rewritten ref, "
                          f"take the attendance-tip line out of the run record, which is then asked by the time of its "
                          f"hold, and the owner attends again")
        past = set(waits.run_git(repo, "rev-list", ref, "--not", since, "--").split())
        return [o for o in rows if o["commit"] in past]
    return [o for o in rows if owner_items.STAMP_RE.fullmatch(o["written-utc"])
            and (since == NO_TIP or o["written-utc"] >= since)]


def print_tip(repo):
    """Where the attendance ref stands on the remote, its commit or `none`, after one fetch -> 0."""
    read_node_tag(repo)
    print(read_cached_tip(repo, ATTENDANCE_REF) or NO_TIP)
    return 0


def run_wait(repo, build, since):
    """The owner's newest record of `build` past the mark `since`, once there is one, or None past
    `flow.wait-ceiling`. No read that fails ends the wait: the first of each kind is said, and the next look goes on.
    A mark refused at two looks running behind a fetch that answered does end it, since no later record can meet it."""
    ends, fetched, said, doubted = time.monotonic() + read_wait_seconds(repo), None, False, False
    answered = refused = False
    while True:
        try:
            if fetched is None or time.monotonic() - fetched >= WAIT_FETCH_S:
                fetched, answered = time.monotonic(), False
                read_node_tag(repo)
                answered = True
        except (waits.Refused, OSError, subprocess.SubprocessError) as exc:
            if not said:
                print(f"{SAY} — the wait goes on without the remote, which did not answer · {exc}", flush=True)
            said = True
        try:
            hit, refused = next(iter(read_owner_records(repo, build, since)), None), False
        except (Refused, OSError, subprocess.SubprocessError) as exc:
            hit = None
            if answered and isinstance(exc, Refused):
                if refused:
                    raise
                refused = True
            elif not doubted:
                print(f"{SAY} — the wait goes on, though the records did not answer · {exc}", flush=True)
                doubted = True
        left = ends - time.monotonic()
        if hit or left <= 0:
            return hit
        time.sleep(min(WAIT_LOOK_S, left))


def read_adds(value):
    """The owner interactions `value` adds: its `[[attendance]]` row in the loop kit's definition."""
    try:
        text = (launch.resolve_kit_dir("loop", "loop.toml", HERE) / "loop.toml").read_text(encoding="utf-8")
        rows = tomllib.loads(text).get("attendance") or []
    except (LookupError, OSError, ValueError) as exc:
        raise Refused(f"the loop definition did not read: {exc}") from None
    for row in rows:
        if row.get("value") == value:
            return list(row.get("adds") or [])
    raise Refused(f"no [[attendance]] row of the loop definition declares {value}")


def read_held_tags(repo, slug):
    """The item tags of the gates the breakpoints of `slug` hold for the owner's confirmation; Refused naming why
    where the list does not answer."""
    rc, out, err = owner_items.run_kit_verb("loop", "breakpoints.py", ["list", "--build", slug], repo,
                                            timeout=VERB_TIMEOUT_S)
    if rc != 0:
        raise Refused(f"the breakpoints of {slug} did not read · {owner_items.read_last_line(out + err)}")
    m = re.search(r"^breakpoints: confirm · (.+)$", out, re.M)
    return m[1].split() if m else []


def print_attendance(args, repo):
    """The `attendance` read -> its exit."""
    check_build_folder(repo, args.build)
    if args.tip:
        return print_tip(repo)
    if args.wait and (args.cached or args.since is None):
        raise Refused("--wait goes with --since <mark>, and never with --cached")
    if args.since is not None:
        if not (args.since == NO_TIP or MARK_RE.fullmatch(args.since) or owner_items.STAMP_RE.fullmatch(args.since)):
            raise Refused(f"--since {args.since!r} is neither what --tip printed, a commit or {NO_TIP}, nor a UTC stamp "
                          f"in whole seconds, such as 2026-12-26T14:00:00Z")
        if args.wait:
            hit = run_wait(repo, args.build, args.since)
        else:
            if not args.cached:
                read_node_tag(repo)
            hit = next(iter(read_owner_records(repo, args.build, args.since)), None)
        print(hit["value"] if hit else f"{SAY} — no attendance record of {args.build} was written since {args.since}")
        return 0 if hit else 1
    value = resolve_attendance(args.build, waits.read_session(), repo, fetch=not args.cached)
    print(value)
    if args.confirms:
        for o in read_owner_records(repo, args.build):
            for tag in o.get("confirms", "").split():
                print(f"confirm · {tag} · {o.get('at') or '-'} · {o['commit'][:12]}")
    return 0 if args.adds is None or args.adds in read_adds(value) else 1


def resolve_attendance(build, session, repo=None, fetch=True):
    """S8: the attendance value in force for `build` asked by `session`: the newest override in force, else the policy
    value of `attendance`; Refused where that read is refused."""
    repo = repo or os.getcwd()
    if fetch:
        read_node_tag(repo)
    for o in read_overrides(repo):
        if (o["scope"] == "repository" or (o["scope"] in ("build", "session") and o["build"] == build
                                           and (o["scope"] == "build" or o["session"] == session != "absent"))):
            return o["value"]
    value, why = owner_items.read_policy_value("attendance", repo)
    if value is None:
        raise Refused(f"attendance · {why}")
    return value


def write_attendance(repo, verb, slug, value, confirm=()):
    """S8: one override written -> the exit; the proof's absence prints the proposal, exit 2. With `confirm`, the value
    in force again and those item tags confirmed at HEAD, each refused where no gate of that tag is held for it."""
    session = waits.read_session()
    scope, why = owner_items.read_policy_value("attendance.scope", repo)
    if scope is None:
        raise Refused(f"attendance.scope · {why}")
    if scope == "session" and session == "absent":
        raise Refused("attendance.scope reads session, and this command runs in none, so its record would never be in "
                      "force: set attendance.scope to build, or to repository")
    driver_tag = read_node_tag(repo)
    if confirm:
        value = resolve_attendance(slug, session, repo, fetch=False)
        held = read_held_tags(repo, slug)
        extra = [t for t in confirm if t not in held]
        if extra:
            raise Refused(f"--confirm {' '.join(extra)} names no gate of {slug} held for your confirmation; held: "
                          f"{' '.join(held) or 'none'}")
    value = value or ("announce" if verb == "attend" else "unattended")
    allowed = read_attendance_values(repo)
    if value not in allowed:
        raise Refused(f"--value {value} is none of {', '.join(allowed)}")
    fields = {"value": value, "scope": scope, "build": slug, "session": session,
              "fleet-tag": resolve_node_tag(repo, driver_tag), "written-utc": waits.derive_utc(time.time())}
    if confirm:
        fields.update(confirms=" ".join(confirm), at=waits.run_git(repo, "rev-parse", "HEAD").strip())
    message = render_record(f"gov-attendance {slug}", fields, fields)
    if profile.check_terminal_proof() is None:
        print(f"{SAY} — proposal · {ATTENDANCE_REF} · {' · '.join(f'{k} {v}' for k, v in fields.items())}: the "
              f"owner writes it at a terminal")
        return 2
    rc, why = write_gov_record(repo, ATTENDANCE_REF, read_cached_tip(repo, ATTENDANCE_REF), message)
    if rc != 0:
        print(f"{SAY} — {'lost' if rc == 1 else 'not written'} · {ATTENDANCE_REF} · {why}")
        return 1 if rc == 1 else 2
    print_step("attendance", slug, f"{value} · {scope}" + (f" · confirmed {fields['confirms']}" if confirm else ""))
    return 0


# ------------------------------------------------------------------------------------------ the command
def run_request(verb, slug, by, repo):
    """S1, S2, S7: the guarded request -> the exit."""
    driver_tag = read_node_tag(repo, slug)
    session, utc = waits.read_session(), waits.derive_utc(time.time())
    req = {"id": derive_request_id(verb, slug, session, utc), "verb": verb, "build": slug, "by": by or "-",
           "session": session, "fleet-tag": resolve_node_tag(repo, driver_tag), "requested-utc": utc}
    if profile.check_terminal_proof() is None:
        print(f"{SAY} — proposal · {LIFE_NS}/{slug} · {' · '.join(f'{k} {req[k]}' for k in LIFE_KEYS)}: the owner "
              f"runs `python lifecycle.py {verb} {slug}{' --by ' + by if by else ''}` at a terminal")
        return 2
    seconds = read_wait_seconds(repo)
    if read_build_lease(repo).get(slug, "absent") in waits.UNHELD:
        rc = waits.declare_wait("owner-request", req["id"], slug, f"{LIFE_NS}/{slug}", seconds, repo=repo)
        if rc != 0:
            return rc
        rc = write_life_request(repo, req)
        if rc == 0:
            print(f"{SAY} — requested · {slug} · {verb} · {req['id']}")
        return rc
    rc = write_life_request(repo, req)
    return rc if rc != 0 else apply_request(req, repo)


def print_requests(slug, repo):
    for r in read_life_requests(slug, repo):
        print(f"{SAY} — request · {slug} · {r['verb']} · {r['id']} · {r['requested-utc']} · by {r['by']}")
    return 0


def build_parser():
    ap = argparse.ArgumentParser(prog="lifecycle.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    for name in VERBS:
        p = sub.add_parser(name)
        p.add_argument("slug")
        p.add_argument("--by")
        p.add_argument("--value")
        p.add_argument("--confirm", action="append", default=[])
    p = sub.add_parser("attendance")
    p.add_argument("--build", required=True)
    one = p.add_mutually_exclusive_group()
    one.add_argument("--since")
    one.add_argument("--confirms", action="store_true")
    one.add_argument("--adds")
    one.add_argument("--tip", action="store_true")
    p.add_argument("--wait", action="store_true")
    p.add_argument("--cached", action="store_true")
    sub.add_parser("requests").add_argument("slug")
    p = sub.add_parser("witness")
    p.add_argument("slug")
    p.add_argument("item")
    for p in sub.choices.values():
        p.add_argument("--repo")
    return ap


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", newline="\n")
    try:
        args = build_parser().parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code else 0
    try:
        if args.repo:
            try:
                os.chdir(args.repo)
            except OSError as exc:
                raise Refused(f"--repo {args.repo} was not entered: {exc.strerror}") from None
        repo = os.getcwd()
        if args.verb == "attendance":
            return print_attendance(args, repo)
        check_build_folder(repo, args.slug)
        if args.verb == "requests":
            return print_requests(args.slug, repo)
        if args.verb == "witness":
            ok = check_life_witness(args.slug, args.item, repo)
            print_step(args.item, args.slug, "witnessed" if ok else "not witnessed")
            return 0 if ok else 1
        if args.verb == "supersede" and not args.by:
            raise Refused("supersede names its successor with --by <slug>, and was given none")
        if args.by and args.verb != "supersede":
            raise Refused(f"--by names a successor, which only supersede takes, not {args.verb}")
        if args.by:
            check_build_folder(repo, args.by, "--by")
        if args.value and args.verb != "attend":
            raise Refused(f"--value names an attendance value, which only attend takes, not {args.verb}")
        if args.confirm and (args.verb != "attend" or args.value):
            raise Refused("--confirm writes the value in force again, so attend alone takes it, and with no --value")
        if args.verb in ("attend", "unattend"):
            return write_attendance(repo, args.verb, args.slug, args.value, args.confirm)
        return run_request(args.verb, args.slug, args.by, repo)
    except (Refused, waits.Refused, owner_items.Refused) as exc:
        print(f"{SAY} — refused · {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
