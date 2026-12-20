#!/usr/bin/env python3
"""act.py — the act as the key (TOOL-dWellOiledMachine-32): minted at launch, held pending until its harness
session id arrives, and recorded once at its exit with its cost and duration.

An act's id is `derive_act_id(node, instance key, launch UTC)`: `act-` and the first 12 hex digits of the
SHA-256 of the three joined by NUL, the node the fleet tag `profile.resolve_repo_fleet_tag` answers and the
instance key the work order's `key`. `build_act_launch(item, work_order, harness, env)` wraps
`launch.launch_act`, which builds and starts nothing: it reads the adapter's newest measured
`preset-session-id` row (`harness.read_capability`) by its value, as the conformance fixture measures it
(TOOL-dWellOiledMachine-67). `yes` appends `--session-id <uuid4>` to the argv and writes that id into the
pending record; `returned` with a measured `start-event` row, `<JSON object type>:<field>`, leaves
`session: pending` for `run_act` to fill from the harness's output stream. `no`, an unmeasured row or any other
value is refused before anything starts, `launch — refused · preset-session-id <value> · the act's session
cannot be known`, and `returned` with no such `start-event` row the same way, naming `start-event`. It returns
`(argv, env, backend, act)`, the env copy carrying `GOV_ACT=<act>`. Its `resume=<id>` form (TOOL-dWellOiledMachine-6
§8 F6) appends `--resume <id>` and no `--session-id`, and records `session: <id>`.

THE PENDING RECORD is `<git-common-dir>/gov/acts/<act>.md`, node-local and never committed, one `key: value`
line per field: `act`, `item`, `work-order` (the work order's key and `task-sha`), `harness`, `session`,
`node`, `cause` (the instance key), `epoch` (the work order's `epoch`, the lease epoch, or `none`), the
pointer `transcript=<harness>:<session>` and `state` (`launching`, `running`, `failed` or `ended`).
`check_act_ready` is the one predicate a committer asks before writing anything bound to the act: ready once
`session` holds an id, not while it reads `pending`.

`run_act(argv, env)` spawns what `build_act_launch` built and returns `(exit, JSON result or None)`, the result
the last stdout line that parses as a JSON object. With `session: pending` it waits at most
`ACT_START_SECONDS` (`GOV_ACT_START_SECONDS` where set) for the start event; past it, it kills the process tree
(`spike.run_tree_kill`), writes `state: failed`, prints `act — launch failed · <act> · no start event in <n>s`
and returns exit 3, so no committed record names the act.

`write_act_record(act, result path, build)` writes the act record once, at the act's exit, through the record
door, `gov_record.py new act --build <slug> --unit <anchor> --title "act <act id>" --caused-by <anchor>`, the
anchor the loop kit's `resolve_build_anchor`, both kits found by the inline `resolve_kit_dir` and run as
processes. `Tokens-in` (the input, cache-creation and cache-read tokens summed) and `Tokens-out` come from the
result's `usage`, `Wall` from its `duration_ms` through `render_wall`, never from a journal time of day;
`trace.cost` `tokens` writes `Wall: withheld` and `none` all three, and a missing result withholds all three
and says so. `trace.identity` `session` writes `Session` and `Transcript`; `act-only` writes both `withheld`;
`salted` writes `Session` as `commit_keys.derive_session_digest` of the id, the value the act binding's
`digest:` carries, and `Transcript` `withheld`, since the path carries the raw id (TOOL-dWellOiledMachine-33
S11). Both keys are read by the policy kit's `get` as a bounded process. After a record it wrote, it runs
`spend.check_spend_cap`, whose lines follow the door's: under a set `build.spend-cap` the build's spend reaching it
ends the build through the driver's `--exhausted <slug> --by spend-cap` (TOOL-dWellOiledMachine-51 S5).

    python act.py read <act>                       the pending record; exit 2 where there is none
    python act.py ready <act>                      exit 0 ready, 1 pending, 2 no pending record
    python act.py record <act> <result.json> [--build <slug>]
                                                   the act record through the door, `--build` defaulting to
                                                   GOV_BUILD; the door's exit, 2 a refusal here
    python act.py --fixture                        AC1 to AC6 over a scratch repository and stub binaries
    python act.py --fixture --case shipped-table   the branch the shipped claude-code table selects, or its
                                                   refusal, launched in a scratch repository

WHAT IT DOES NOT CHECK: that a measured row is true of the binary, which the conformance fixture measures; and
that the start event's id is the session's.
"""
import datetime
import hashlib
import hmac
import json
import os
import pathlib
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
import uuid

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import FX_REMOTE, remove_tree  # noqa: E402  the fixtures' remote, and the tree removal
import harness  # noqa: E402
import launch  # noqa: E402
import profile  # noqa: E402
import spike  # noqa: E402

ACT_START_SECONDS = 60
ACT_RE = re.compile(r"act-[0-9a-f]{12}")
SESSION_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}")
PENDING = "pending"
WITHHELD = "withheld"
REFUSED = "launch — refused · %s %s · the act's session cannot be known"
FIELDS = ("act", "item", "work-order", "harness", "session", "node", "cause", "epoch", "transcript", "state")


def derive_act_id(node, instance_key, launch_utc):
    """`act-` and the first 12 hex digits of the SHA-256 of the three values joined by NUL (S1)."""
    raw = "\0".join((str(node), str(instance_key), str(launch_utc))).encode("utf-8")
    return "act-" + hashlib.sha256(raw).hexdigest()[:12]


def render_wall(seconds):
    """`45s` under a minute, `7m47s` under an hour, `1h02m` beyond; `withheld` for None. The roles kit's
    `render_wall` forms, carried here since a kit imports no sibling."""
    if seconds is None:
        return WITHHELD
    seconds = int(seconds)
    if seconds < 60:
        return "%ds" % seconds
    if seconds < 3600:
        return "%dm%02ds" % divmod(seconds, 60)
    return "%dh%02dm" % (seconds // 3600, seconds % 3600 // 60)


def resolve_acts_dir(repo=None):
    """`<git-common-dir>/gov/acts` of the repository at `repo` (the working directory where None)."""
    p = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=repo, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=60)
    if p.returncode != 0:
        raise ValueError("act — refused · no git repository here: %s" % p.stderr.strip())
    common = pathlib.Path(p.stdout.strip())
    return (common if common.is_absolute() else pathlib.Path(repo or os.getcwd()) / common) / "gov" / "acts"


def write_act_pending(record, repo=None):
    """Write `record`, a dict of `FIELDS` with `transcript` the pointer `<harness>:<session>`, as the act's
    pending record, replaced whole so a reader never sees half of it. -> its path."""
    folder = resolve_acts_dir(repo)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / ("%s.md" % record["act"])
    text = "".join("transcript=%s\n" % record[k] if k == "transcript" else "%s: %s\n" % (k, record[k])
                   for k in FIELDS)
    tmp = path.with_name("%s.%d.tmp" % (path.name, os.getpid()))
    tmp.write_bytes(text.encode("utf-8"))
    for _attempt in range(50):   # a reader holding the file open on Windows refuses the replace for a moment
        try:
            os.replace(tmp, path)
            return path
        except PermissionError:
            time.sleep(0.02)
    os.replace(tmp, path)
    return path


def read_act(act, repo=None):
    """The pending record of `act` as a dict, `transcript` the pointer after `transcript=`; None where none."""
    path = resolve_acts_dir(repo) / ("%s.md" % act)
    try:
        text = path.read_bytes().decode("utf-8", "replace")
    except OSError:
        return None
    out = {}
    for line in text.splitlines():
        if line.startswith("transcript="):
            out["transcript"] = line[len("transcript="):]
        elif ": " in line:
            key, _sep, value = line.partition(": ")
            out[key] = value
    return out


def check_act_ready(act, repo=None):
    """True once the act's `session` holds an id, False while it reads `pending` or no record exists (S4)."""
    rec = read_act(act, repo)
    return bool(rec and rec.get("session") and rec["session"] != PENDING)


def write_act_session(act, session, state, repo=None):
    """The pending record of `act` with `session`, its transcript pointer and `state` moved."""
    rec = read_act(act, repo)
    if session is not None:
        rec["session"] = session
        rec["transcript"] = "%s:%s" % (rec["harness"], session)
    rec["state"] = state
    write_act_pending(rec, repo)


def build_act_launch(item, work_order, harness_name, env, repo=None, resume=None):
    """One act's launch, minted (S3): `(argv, env, backend, act)`. The act id is derived and its pending record
    written before anything starts; `launch.LaunchRefused` where the adapter's rows key no session id (67 S1).
    Given `resume`, a harness session id, the launch resumes that session (TOOL-dWellOiledMachine-6 §8 F6):
    `--resume <id>` and no `--session-id`, the preset branch and its refusal skipped, the record's `session`
    reading `<id>`, since a resumed session keeps its parent's id."""
    preset = False
    if resume is not None and not SESSION_RE.fullmatch(str(resume)):   # never a flag riding in as the id
        raise launch.LaunchRefused("launch — refused · resume %r is not a session id" % str(resume)[:40])
    if resume is None:
        row = harness.read_capability(harness_name, "preset-session-id")
        value = str(row["value"]) if row else harness.UNMEASURED
        if value == "returned":
            event = harness.read_capability(harness_name, "start-event")
            if not (event and ":" in str(event["value"])):
                raise launch.LaunchRefused(REFUSED % ("start-event", event["value"] if event else harness.UNMEASURED))
        elif value != "yes":
            raise launch.LaunchRefused(REFUSED % ("preset-session-id", value))
        preset = value == "yes"
    argv, env, backend = launch.launch_act(item, work_order, harness_name, env, workspace=repo)
    launch_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    node = profile.resolve_repo_fleet_tag(repo or os.getcwd()) or "none"
    key = str(work_order.get("key") or "none")
    act = derive_act_id(node, key, launch_utc)
    session = str(resume) if resume is not None else str(uuid.uuid4()) if preset else PENDING
    if resume is not None:
        argv = argv + ["--resume", session]
    elif preset:
        argv = argv + ["--session-id", session]
    write_act_pending({"act": act, "item": item, "work-order": "%s·task-sha %s" % (key, work_order.get("task-sha") or "none"),
                       "harness": harness_name, "session": session, "node": node, "cause": key,
                       "epoch": work_order.get("epoch") or "none", "transcript": "%s:%s" % (harness_name, session),
                       "state": "launching"}, repo)
    # TOOL-dWellOiledMachine-79 S14: the act's committer, after launch_env's filter, from the one writer of it;
    # imported here, since commit_queue imports this module.
    import commit_queue
    return argv, dict(env, GOV_ACT=act, **commit_queue.read_act_identity(act)), backend, act


def read_start_event(line, kind, field):
    """The id a stdout line carries as its start event, `{"type": kind, field: id}`, or None."""
    try:
        obj = json.loads(line)
    except ValueError:
        return None
    value = obj.get(field) if isinstance(obj, dict) and obj.get("type") == kind else None
    return value if isinstance(value, str) and value else None


def run_act(argv, env, repo=None):
    """Spawn what `build_act_launch` built: `(exit, JSON result or None)` (S5). A pending session waits for the
    adapter's start event at most `ACT_START_SECONDS`, `GOV_ACT_START_SECONDS` where set; past it the process
    tree is killed, the record reads `state: failed` and the exit is 3."""
    act = env["GOV_ACT"]
    rec = read_act(act, repo)
    if rec is None:
        raise ValueError("act — refused · %s has no pending record" % act)
    bound = int(env.get("GOV_ACT_START_SECONDS") or os.environ.get("GOV_ACT_START_SECONDS") or ACT_START_SECONDS)
    pending = rec.get("session") == PENDING
    kind = field = None
    if pending:
        kind, _sep, field = str(harness.read_capability(rec["harness"], "start-event")["value"]).partition(":")
    exe = shutil.which(argv[0], path=env.get("PATH")) or argv[0]   # a `.cmd` shim resolves through PATHEXT
    proc = subprocess.Popen([exe, *argv[1:]], env=env, cwd=repo, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.DEVNULL, start_new_session=os.name != "nt")
    lines = queue.Queue()

    def read_lines():
        for raw in proc.stdout:
            lines.put(raw.decode("utf-8", "replace"))
        lines.put(None)

    threading.Thread(target=read_lines, daemon=True).start()
    seen, deadline, done = [], time.monotonic() + bound, False
    if not pending:
        write_act_session(act, None, "running", repo)
    while pending:
        try:
            line = lines.get(timeout=max(0.0, deadline - time.monotonic()))
        except queue.Empty:
            line = None
            done = True
        if line is None:
            break
        seen.append(line)
        session = read_start_event(line, kind, field)
        if session:
            write_act_session(act, session, "running", repo)
            pending = False
    if pending:
        if done or proc.poll() is None:
            spike.run_tree_kill(proc)
        write_act_session(act, None, "failed", repo)
        print("act — launch failed · %s · no start event in %ds" % (act, bound))
        return 3, None
    while True:
        line = lines.get()
        if line is None:
            break
        seen.append(line)
    rc = proc.wait()
    write_act_session(act, None, "ended", repo)
    result = None
    for line in reversed(seen):
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if isinstance(obj, dict):
            result = obj
            break
    return rc, result


def read_act_policy(key, repo=None):
    """`key` as the policy kit's `policy.py get` prints it in the repository at `repo`; ValueError naming why."""
    try:
        kit = launch.resolve_kit_dir("policy", "policy.py", HERE)
        p = subprocess.run([sys.executable, str(kit / "policy.py"), "get", key], cwd=repo, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=launch.GET_BOUND)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError("act — refused · %s is unread: %s" % (key, exc)) from None
    if p.returncode != 0:
        raise ValueError("act — refused · %s is unread: %s" % (key, (p.stderr.strip().splitlines() or ["exit %d" % p.returncode])[-1]))
    return p.stdout.strip()


def resolve_act_anchor(build, repo):
    """The build's anchor unit, the loop kit's `resolve_build_anchor` run as a process; ValueError where none."""
    loop = launch.resolve_kit_dir("loop", "loop_transition.py", HERE)
    p = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, sys.argv[1]); import loop_transition as t; "
                        "print(t.resolve_build_anchor(sys.argv[2], sys.argv[3]) or '')", str(loop), build, str(repo)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
    anchor = p.stdout.strip()
    if p.returncode != 0 or not anchor:
        raise ValueError("act — refused · the build %s has no anchor unit: %s" % (build, (p.stderr.strip() or "none")[-200:]))
    return anchor


def write_act_record(act, result_path, build, repo=None):
    """The act record of `act`, once, at its exit, through the record door (S7 to S9): `(exit, the door's lines)`.
    ValueError where the act is not ready, no build is named, or a policy key or the anchor is unread."""
    repo = repo or os.getcwd()
    rec = read_act(act, repo)
    if rec is None or not check_act_ready(act, repo):
        raise ValueError("act — refused · %s is not ready: its session id is pending or it has no record" % act)
    if not build:
        raise ValueError("act — refused · no build named: give --build or set GOV_BUILD")
    cost, identity = read_act_policy("trace.cost", repo), read_act_policy("trace.identity", repo)
    try:
        result = json.loads(pathlib.Path(result_path).read_bytes().decode("utf-8"))
    except (OSError, ValueError, TypeError):
        result = None
    lines = [] if isinstance(result, dict) else ["act — no JSON result at %s, so cost and wall are withheld" % result_path]
    result = result if isinstance(result, dict) else {}
    usage = result.get("usage") if isinstance(result.get("usage"), dict) else {}
    ins = [usage.get(k) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")]
    tin = str(sum(n for n in ins if isinstance(n, int))) if isinstance(ins[0], int) else WITHHELD
    tout = str(usage["output_tokens"]) if isinstance(usage.get("output_tokens"), int) else WITHHELD
    ms = result.get("duration_ms")
    wall = render_wall(ms // 1000) if isinstance(ms, int) and ms >= 0 else WITHHELD
    if cost != "tokens+wall":
        wall = WITHHELD
    if cost == "none":
        tin = tout = WITHHELD
    shown = identity == "session"
    session = rec["session"] if shown else WITHHELD
    if identity == "salted":   # the digest the binding carries; the transcript path holds the raw id (33 S11)
        import commit_keys
        try:
            session = commit_keys.derive_session_digest(rec["session"], repo)
        except LookupError as exc:
            raise ValueError("act — refused · salted needs a node salt: %s" % exc) from None
    anchor = resolve_act_anchor(build, repo)
    fields = (("Act", act), ("Item", rec.get("item")), ("Work-order", rec.get("work-order")),
              ("Harness", rec.get("harness")), ("Session", session),
              ("Node", rec.get("node")), ("Cause", rec.get("cause")), ("Epoch", rec.get("epoch")),
              ("Transcript", "transcript=%s" % rec.get("transcript") if shown else WITHHELD),
              ("Tokens-in", tin), ("Tokens-out", tout), ("Wall", wall))
    door = launch.resolve_kit_dir("memory-tree", "gov_record.py", HERE) / "gov_record.py"
    p = subprocess.run([sys.executable, str(door), "new", "act", "--build", build, "--unit", anchor, "--title",
                        "act %s" % act, "--caused-by", anchor,
                        *(x for k, v in fields for x in ("--field", "%s=%s" % (k, v or "none")))],
                       cwd=repo, capture_output=True, text=True, encoding="utf-8", errors="replace",
                       stdin=subprocess.DEVNULL, timeout=600)
    lines += (p.stdout + p.stderr).strip().splitlines()
    if p.returncode == 0 and any(ln.startswith("wrote ") for ln in lines):
        import spend   # TOOL-dWellOiledMachine-51 S5: a set cap is checked after each record written, never before
        try:
            lines += spend.check_spend_cap(repo, build)[1]
        except (ValueError, LookupError, OSError, subprocess.SubprocessError) as exc:
            lines.append("spend — NOTE · the cap was not checked: %s" % exc)
    return p.returncode, lines


# ------------------------------------------------------------------------------------------ the fixture
STUB = r'''import json, os, sys, time
mode = os.environ.get("ACT_STUB", "result")
pid = os.environ.get("ACT_STUB_PID")
if pid:
    open(pid, "w").write(str(os.getpid()))
result = {"type": "result", "duration_ms": 467000, "session_id": "stub",
          "usage": {"input_tokens": 100, "cache_creation_input_tokens": 20, "cache_read_input_tokens": 3,
                    "output_tokens": 512}}
if mode == "delayed":
    time.sleep(1)
    print(json.dumps({"type": "system", "subtype": "init", "session_id": os.environ["ACT_STUB_SESSION"]}), flush=True)
    time.sleep(0.5)
elif mode == "silent":
    time.sleep(120)
print(json.dumps(result), flush=True)
'''
TABLE = ('[install]\nskill = ".claude/skills"\n\n[[capability]]\nname = "preset-session-id"\nvalue = "%s"\n'
         'measured-on = "2026-12-07"\nbinary-version = "9.9.9"\n\n[[capability]]\nname = "bare-default"\nvalue = "no"\n'
         'measured-on = "2026-12-07"\nbinary-version = "9.9.9"\n')   # launch_act refuses an unmeasured bare row (56 S6)
EVENT = '\n[[capability]]\nname = "start-event"\nvalue = "system:session_id"\nmeasured-on = "2026-12-07"\nbinary-version = "9.9.9"\n'
ORDER = {"role": "fx", "fan": 2, "script": "fx.js", "text": "x", "key": "item.fx.unit@pass-1#0a1b2c3d",
         "task-sha": "7c2a91b04e13", "epoch": "4"}
SHIPPED_RE = re.compile(r"launch — (branch preset|branch returned|refused) · preset-session-id \S+( · .+)?")


def run_pid_probe(verb, *args, here=HERE) -> str:
    """The unattended library's pid probe `verb`, `check_pid_alive <pid> [image] [not-after-utc]` or
    `read_pid_image <pid>`, sourced and run under bash -> its last stdout line, empty where the library, bash or the
    probe does not answer (TOOL-dWellOiledMachine-90 S32)."""
    if verb not in ("check_pid_alive", "read_pid_image"):
        raise ValueError(f"no pid probe {verb!r}")
    import hosts   # here, not at the top: only a caller probing a recorded pid needs the bash resolver
    try:
        lib = launch.resolve_kit_dir("unattended", "lib-unattended.sh", here) / "lib-unattended.sh"
        p = subprocess.run([hosts.resolve_bash(str(lib)), "-c", '. "$1" >/dev/null 2>&1; shift; "$@"', "_", str(lib),
                            verb, *map(str, args)], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=120)
    except (LookupError, OSError, subprocess.TimeoutExpired):
        return ""
    return (p.stdout.strip().splitlines() or [""])[-1].strip()


def check_alive(pid):
    """Whether process `pid` is alive."""
    if os.name == "nt":
        p = subprocess.run(["tasklist", "/FI", "PID eq %d" % pid, "/NH"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
        return str(pid) in p.stdout
    try:
        os.kill(pid, 0)
    except OSError:
        return False
    return True


def run_fixture():
    """AC1 to AC6 over a scratch repository under the host temp directory: `act: PASS`, exit 0, or one `act: FAIL`
    line per failure, exit 1."""
    import tempfile
    bad, seen = [], []

    def check(case, ok, got=""):
        seen.append(case)
        print("act: %s · %s%s" % ("ok" if ok else "FAIL", case, "" if ok else " · %s" % (got,)))
        if not ok:
            bad.append(case)

    for k in [k for k in os.environ if k.startswith(("GIT_", "GOV_"))]:
        del os.environ[k]
    a1, a2 = derive_act_id("d", "k@p#1", "t1"), derive_act_id("d", "k@p#1", "t1")
    check("AC1 one input twice is one act id of 12 hex digits, another launch time another",
          a1 == a2 and ACT_RE.fullmatch(a1) and derive_act_id("d", "k@p#1", "t2") != a1, (a1, a2))
    top = pathlib.Path(tempfile.mkdtemp(prefix="act-"))
    repo, unit = top / "r", "EXMP-tAct-1"
    try:
        tree = launch.resolve_kit_dir("memory-tree", "gov_record.py", HERE)
        files = {".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="example:EXMP"\n', ".unattended.conf": 'RUN_CLAIMS="on"\n',
                 "memory/builds/tAct/README.md": "# tAct\n",
                 "memory/builds/tAct/spec/2026-12-07-spec-%s.md" % unit:
                     "# %s — a unit\n\n**Status:** INPROGRESS · rev-1 · 2026-12-07 · node a · Tier-2 · base 0123abcd\n" % unit,
                 "%s/%s/record-kinds.toml" % (HERE.parent.name, tree.name): (tree / "record-kinds.toml").read_text(encoding="utf-8")}
        for rel, text in files.items():
            (repo / rel).parent.mkdir(parents=True, exist_ok=True)
            (repo / rel).write_text(text, encoding="utf-8", newline="\n")

        def run_git(*args):
            return subprocess.run(["git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid", *args], cwd=repo,
                                  capture_output=True, text=True, encoding="utf-8", timeout=60).stdout

        def set_policy(cost, identity):
            (repo / ".governance").mkdir(exist_ok=True)
            # the salt from the stub store `env-injected` reads, never the node's own (33 AC11)
            (repo / ".governance" / "policy.toml").write_text('[trace]\ncost = "%s"\nidentity = "%s"\n\n[runtime]\n'
                                                              'secret-home = "env-injected"\n' % (cost, identity),
                                                              encoding="utf-8", newline="\n")
            run_git("add", "-A")
            run_git("commit", "-q", "--no-verify", "-m", "%s %s" % (cost, identity))
            run_git("push", "-q", FX_REMOTE, "HEAD:refs/heads/main")   # the policy kit reads the landed tip

        # the build lease is read against a remote, so the repository has a bare one
        subprocess.run(["git", "init", "-q", "--bare", "--template=", str(top / "o.git")], capture_output=True, timeout=60)
        run_git("init", "-q", "--template=")
        run_git("symbolic-ref", "HEAD", "refs/heads/main")
        run_git("remote", "add", FX_REMOTE, (top / "o.git").as_posix())
        set_policy("tokens+wall", "session")
        subprocess.run(["git", "symbolic-ref", "HEAD", "refs/heads/main"], cwd=top / "o.git", capture_output=True,
                       timeout=60)
        run_git("fetch", "-q", FX_REMOTE)
        bin_dir, tables = top / "bin", {"claude-shaped": "yes", "codex-shaped": "returned"}
        bin_dir.mkdir()
        (top / "stub.py").write_text(STUB, encoding="utf-8")
        if os.name == "nt":
            (bin_dir / "claude.cmd").write_text('@"%s" "%s" %%*\r\n' % (sys.executable, top / "stub.py"), encoding="utf-8")
        else:
            (bin_dir / "claude").write_text('#!/bin/sh\nexec "%s" "%s" "$@"\n' % (sys.executable, top / "stub.py"), encoding="utf-8")
            (bin_dir / "claude").chmod(0o755)
        for name, value in tables.items():
            (top / name).mkdir()
            (top / name / "claude-code.toml").write_text(TABLE % value + (EVENT if value == "returned" else ""), encoding="utf-8")
        env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ.get("PATH", ""))
        stub_pid = str(top / "pid")   # a fixture key, added after the launch's filter (37 S4)
        order = ORDER
        os.environ["GOV_HARNESS_TABLES"] = str(top / "claude-shaped")
        argv, aenv, _backend, act = build_act_launch("item.fx.unit", order, "claude-code", env, repo)
        rec = read_act(act, repo) or {}
        sid = argv[argv.index("--session-id") + 1] if "--session-id" in argv else None
        check("AC2 a preset adapter launches with --session-id <uuid>, its record holding that id before the spawn",
              bool(sid) and re.fullmatch(r"[0-9a-f-]{36}", sid) and rec.get("session") == sid
              and rec.get("state") == "launching", (argv[-2:], rec))
        check("79 AC14 the act launch's env carries GOV_ACT, GOV_SESSION_KIND=act and the act's committer",
              aenv.get("GOV_ACT") == act and aenv.get("GOV_SESSION_KIND") == "act"
              and aenv.get("GIT_COMMITTER_EMAIL") == f"{act}@gov-act.invalid", sorted(aenv))
        rc, result = run_act(argv, dict(aenv, ACT_STUB="result", ACT_STUB_PID=stub_pid), repo)
        check("AC2 ...and run_act returns the stub's JSON result, the record ended",
              rc == 0 and isinstance(result, dict) and (read_act(act, repo) or {}).get("state") == "ended", (rc, result))
        (top / "result.json").write_text(json.dumps(result), encoding="utf-8")
        del os.environ["GOV_HARNESS_TABLES"]
        try:
            build_act_launch("item.fx.unit", order, "claude-code", env, repo)
            refused = ""
        except launch.LaunchRefused as exc:
            refused = str(exc)
        check("AC2 the shipped unmeasured row is refused naming the row and its value",
              refused == REFUSED % ("preset-session-id", "unmeasured"), refused)
        p = subprocess.run([sys.executable, str(HERE / "act.py"), "--fixture", "--case", "shipped-table"], cwd=repo,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        row = harness.read_capability("claude-code", "preset-session-id")
        shown = p.stdout.strip()
        check("67 AC1 --case shipped-table prints the branch the shipped table selects, naming its value",
              p.returncode == 0 and bool(SHIPPED_RE.fullmatch(shown))
              and " preset-session-id %s" % (row["value"] if row else "unmeasured") in shown, (p.returncode, shown, p.stderr[-300:]))
        for name, value, event, want in (("unmeasured-shaped", "unmeasured", "", ("preset-session-id", "unmeasured")),
                                         ("no-shaped", "no", EVENT, ("preset-session-id", "no")),
                                         ("eventless-shaped", "returned", "", ("start-event", "unmeasured"))):
            (top / name).mkdir()
            (top / name / "claude-code.toml").write_text(TABLE % value + event, encoding="utf-8")
            os.environ["GOV_HARNESS_TABLES"] = str(top / name)
            try:
                build_act_launch("item.fx.unit", order, "claude-code", env, repo)
                refused = ""
            except launch.LaunchRefused as exc:
                refused = str(exc)
            check("67 AC2 a planted %s preset-session-id row%s is refused before anything starts"
                  % (value, "" if event or value != "returned" else " with no start-event row"),
                  refused == REFUSED % want, refused)
        del os.environ["GOV_HARNESS_TABLES"]
        os.environ["GOV_HARNESS_TABLES"] = str(top / "codex-shaped")
        argv2, aenv2, _b, act2 = build_act_launch("item.fx.unit", order, "claude-code", env, repo)
        want = str(uuid.uuid4())
        got = {}
        worker = threading.Thread(target=lambda: got.update(r=run_act(argv2, dict(aenv2, ACT_STUB="delayed",
                                                                                   ACT_STUB_SESSION=want,
                                                                                   ACT_STUB_PID=stub_pid), repo)))
        worker.start()
        time.sleep(0.4)
        early = (read_act(act2, repo) or {}).get("session"), check_act_ready(act2, repo)
        cli = subprocess.run([sys.executable, str(HERE / "act.py"), "ready", act2], cwd=repo, capture_output=True,
                             timeout=60).returncode
        worker.join(60)
        late = (read_act(act2, repo) or {}).get("session"), check_act_ready(act2, repo)
        cli2 = subprocess.run([sys.executable, str(HERE / "act.py"), "ready", act2], cwd=repo, capture_output=True,
                              timeout=60).returncode
        check("AC3 within the first second the record reads pending and ready exits 1", early == (PENDING, False)
              and cli == 1 and "--session-id" not in argv2, (early, cli))
        check("AC3 after the start event the record holds its id and ready exits 0",
              late == (want, True) and cli2 == 0 and (got.get("r") or (None,))[0] == 0, (late, cli2, got))
        argv3, aenv3, _b, act3 = build_act_launch("item.fx.unit", order, "claude-code", env, repo)
        t0 = time.monotonic()
        import contextlib
        import io
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc3, _r = run_act(argv3, dict(aenv3, ACT_STUB="silent", GOV_ACT_START_SECONDS="2", ACT_STUB_PID=stub_pid),
                              repo)
        took = time.monotonic() - t0
        time.sleep(1)
        pid = int((top / "pid").read_text(encoding="utf-8") or 0)
        check("AC4 a silent stub fails the launch: the line, exit 3, no stub alive, state failed, nothing committed",
              rc3 == 3 and buf.getvalue().strip() == "act — launch failed · %s · no start event in 2s" % act3
              and took < 30 and not check_alive(pid) and (read_act(act3, repo) or {}).get("state") == "failed"
              and not list((repo / "memory/builds/tAct").rglob("*-act-*.md")),
              (rc3, buf.getvalue(), round(took, 1), check_alive(pid), read_act(act3, repo)))
        del os.environ["GOV_HARNESS_TABLES"]

        def read_fields(lines):
            # `exists` where an earlier call wrote the same fields: salted withholds what act-only does
            hit = next((re.match(r"(?:wrote|exists) (\S+)", ln) for ln in lines if ln.startswith(("wrote ", "exists "))),
                       None)
            if not hit:
                return {}
            text = (repo / hit.group(1)).read_text(encoding="utf-8")
            return dict(re.findall(r"^- \*\*([A-Za-z-]+):\*\* (.+)$", text, re.M))

        result_path = str(top / "result.json")
        rc, lines = write_act_record(act, result_path, "tAct", repo)
        f = read_fields(lines)
        check("AC5 tokens+wall: the record's Act, Caused-by, Tokens-in, Tokens-out and Wall from duration_ms",
              rc == 0 and f.get("Act") == act and f.get("Caused-by") == unit and f.get("Tokens-in") == "123"
              and f.get("Tokens-out") == "512" and f.get("Wall") == "7m47s", (rc, lines, f))
        check("AC6 session: Session holds the UUID and Transcript the pointer",
              f.get("Session") == sid and f.get("Transcript") == "transcript=claude-code:%s" % sid, f)
        rc, lines = write_act_record(act, result_path, "tAct", repo)
        check("AC5 a second call for the act writes nothing new", rc == 0 and any(ln.startswith("exists ") for ln in lines),
              lines)
        os.environ["GOV_SECRET_NODE_SALT"] = "fixture-store-salt"   # the secret reference's env form (79 S7)
        digest = hmac.new(b"fixture-store-salt", sid.encode("utf-8"), hashlib.sha256).hexdigest()
        shown = (sid, "transcript=claude-code:%s" % sid)
        for cost, identity, want_cost, want_ids in (("tokens", "session", ("123", "512", WITHHELD), shown),
                                                    ("none", "session", (WITHHELD,) * 3, shown),
                                                    ("tokens+wall", "act-only", ("123", "512", "7m47s"), (WITHHELD,) * 2),
                                                    ("tokens+wall", "salted", ("123", "512", "7m47s"), (digest, WITHHELD))):
            set_policy(cost, identity)
            # salted writes fields act-only did not, so its record is a new act's: a copy of the pending record
            rec_act = derive_act_id("d", "salted", "t") if identity == "salted" else act
            if rec_act != act:
                write_act_pending(dict(read_act(act, repo), act=rec_act), repo)
            rc, lines = write_act_record(rec_act, result_path, "tAct", repo)
            f = read_fields(lines)
            ids = (f.get("Session"), f.get("Transcript"))
            check("AC5 AC6 trace.cost %s, trace.identity %s%s" % (cost, identity, " (33 AC11: Session the digest)"
                                                                  if identity == "salted" else ""),
                  rc == 0 and (f.get("Tokens-in"), f.get("Tokens-out"), f.get("Wall")) == want_cost and ids == want_ids,
                  (rc, lines, f))
        del os.environ["GOV_SECRET_NODE_SALT"]
    except (OSError, ValueError, subprocess.SubprocessError, launch.LaunchRefused) as exc:
        check("the fixture ran", False, exc)
    finally:
        remove_tree(top)
    print("act: %s — %d case(s) · %d failed" % ("FAIL" if bad else "PASS", len(seen), len(bad)))
    return 1 if bad else 0


def run_shipped_table():
    """`--case shipped-table` (67 S4): `build_act_launch` against the shipped claude-code table in a scratch
    repository under the host temp directory, printing the branch it took and the row's value, or its refusal."""
    import tempfile
    os.environ.pop("GOV_HARNESS_TABLES", None)
    repo = pathlib.Path(tempfile.mkdtemp(prefix="act-"))
    try:
        subprocess.run(["git", "init", "-q", "--template=", str(repo)], capture_output=True, timeout=60)
        argv, _env, _backend, _act = build_act_launch("item.fx.unit", ORDER, "claude-code", dict(os.environ), repo)
        print("launch — branch %s · preset-session-id %s" % (("preset", "yes") if "--session-id" in argv
                                                             else ("returned", "returned")))
    except launch.LaunchRefused as exc:
        print(exc)
    finally:
        remove_tree(repo)
    return 0


def main(argv):
    import argparse
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv == ["--fixture"]:
        return run_fixture()
    if argv == ["--fixture", "--case", "shipped-table"]:
        return run_shipped_table()
    ap = argparse.ArgumentParser(prog="act.py")
    sub = ap.add_subparsers(dest="verb", required=True)
    for verb in ("read", "ready"):
        sub.add_parser(verb).add_argument("act")
    r = sub.add_parser("record")
    r.add_argument("act")
    r.add_argument("result")
    r.add_argument("--build", default=os.environ.get("GOV_BUILD"))
    args = ap.parse_args(argv)
    try:
        if args.verb == "ready":
            rec = read_act(args.act)
            return 2 if rec is None else 0 if check_act_ready(args.act) else 1
        if args.verb == "read":
            rec = read_act(args.act)
            if rec is None:
                print("act — refused · %s has no pending record" % args.act, file=sys.stderr)
                return 2
            for k in FIELDS:
                print("transcript=%s" % rec.get(k) if k == "transcript" else "%s: %s" % (k, rec.get(k)))
            return 0
        rc, lines = write_act_record(args.act, args.result, args.build)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
