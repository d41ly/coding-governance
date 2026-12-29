#!/usr/bin/env python3
"""supervise.py — the supervisor (I21, TOOL-dWellOiledMachine-6): one process per build lease this node holds,
started and restarted by the node tick (`resume-tick.sh`'s `run_supervisors`), launching one act session per role
act and running command items only through their adapter rows.

    python supervise.py run <slug> --epoch <n> [--adopt <act>]...   the supervisor, beating until its fence moves (exit 3)
                                                                     or its lease ends (exit 0)
    python supervise.py --check-adapters [<points file>]             every point.command-adapters row through
                                                                     check_command_adapter_row: 0 · 1 a refused row · 2 unread
    python supervise.py --check-actors [<points file>]               each kind point.actor-kinds declares, its
                                                                     handler: 0 · 1 a kind with none · 2 unread
    python supervise.py resume-argv <slug> <session> <payload file>  the tick's stalled-run resume argv, NUL-separated
    python supervise.py restart-argv <slug> <payload file>           the tick's held-run restart argv, a fresh session
                                                                     (TOOL-dWellOiledMachine-28 S6), NUL-separated
    python supervise.py serve --session <id>                         the session's executor (TOOL-dWellOiledMachine-45
                                                                     S5): each call its hook handed past the hold,
                                                                     launched in its turn; exit 0 once idle
    python supervise.py --fixture [--plant <case>]                   AC1 to AC8, TOOL-dWellOiledMachine-78's AC1 to
                                                                     AC4, 80's AC1 to AC3, 83's AC2, 89's AC1 to
                                                                     AC3, 8's AC6, 74's AC3, 7's AC7 and 9's AC5
                                                                     and AC6, over a scratch install

THE PID FILE is `<git-common-dir>/gov/supervisors/<slug>.pid`, its first line `<pid> <start utc> <image>`, the
shape the tick's `check_pid_alive` reads, and the supervisor's own write a second, `epoch <n>`, the epoch this node
holds, which an act session's gated call is held to (TOOL-dWellOiledMachine-7 S2). The tick writes it first with the launcher's pid, so a second tick inside the
supervisor's start reads it live; the supervisor rewrites it with its own at start and removes it at its exit. The
tick starts one only under its claim `<slug>.starting` beside it, taken through the unattended kit library's
`write_dir_lock` (TOOL-dWellOiledMachine-83), and reads `unknown` as live (TOOL-dWellOiledMachine-78).

A BEAT, every SUPERVISOR_BEAT_SECONDS, in order (S1): the fence (S7), the build lease re-read from the remote, its
fleet tag and status through the unattended kit's `--claims` and its epoch as the sixth TAB field of `--lease
status build <slug>`; an epoch past the one this process was started with, or a fleet tag other than the one its
first read saw, kills every act session it launched through `reap.py --kill`, journals `act-killed` with
`reason=fenced`, removes the pid file and exits 3. Then each act session that ended: `act-exit` with
`witness=missing` where a commit it made has no `commit-msg` line in `<git-common-dir>/gov/commit-witness.log`, and
`witness=void` where `act_binding.run_reconcile` found an agent its harness declares no spawn for, its
act record through `act.write_act_record`, the `shared_rows` its JSON result returns committed alone (S10), and a
relaunch where it exited non-zero, as an error or at `--max-turns` (S5). Then the owner's controls: a `held` lease
launches nothing; neither does a limit hold (S9), the slug's last recorder `stall` journal line, one carrying
`error=`, newer than its last `act-launch`, `limit-hold` close or hand-over line, whose `reset`, the stall
recorder's (TOOL-dWellOiledMachine-65), is still ahead, `reset=none` read as the hold ceiling past the line
(TOOL-dWellOiledMachine-90 S43), journaled `limit-hold` once per reset and written to the node's plan
ledger as the act harness's pool read at 0 hours until the reset (TOOL-dWellOiledMachine-53 S8), and declared once
as the wait `limit-hold <act> <slug>` (TOOL-dWellOiledMachine-47 S1, `waits.declare_wait`, `on` `-`), its deadline
`runtime.hold-ceiling` hours read by the policy kit's `get`, a refusal taking the catalogue default 6 with its line
printed, its outcome the holder-only `hand-over`; at the reset the wait is closed, journaled `limit-hold` with `state=closed`, and launches go on. Then the pending relaunches and
the position engine's answer, `position.py <slug> --json` of the loop kit: an `act` whose actor is `role:<name>`
launches one act session (S4), `command:<name>` or `executor:<name>` runs through its adapter row (S8), `hook` and
`owner` launch nothing and are asked again at the next beat, and a kind `check_actor_handler` answers no handler
for is refused and journaled `refusal` (TOOL-dWellOiledMachine-25 S6, `point.actor-kinds`); `invalid-input` launches
nothing and raises the owner item `invalid-input` keyed by the path its reason names, at once (TOOL-dWellOiledMachine-47
S8). While the `attendance` value `breakpoints.py list` prints adds `announce`, the answer is announced
first (TOOL-dWellOiledMachine-26): `step.py`'s line once with ` · begins` where attendance begins, else before each
act launched or command run, appended to `<git-common-dir>/gov/announce/<slug>.log`; an announcement refused never
holds the act. Last, `unattended.sh --beat <slug>`, the lease's liveness. Every sibling kit is a process found by
`launch.resolve_kit_dir` from this kit's directory, since a kit imports no sibling kit.

THE CEILINGS (TOOL-dWellOiledMachine-47). Before the exits, `reap_past_ceiling`: each act session this supervisor
launched or adopted, its pid a row of the slug's process ledger, alive longer than `runtime.act-ceiling` hours since
its `act-launch` line, is killed through `reap.py --kill` and journaled `act-killed` with `reason=act-ceiling`, its
slots released at its exit; a session with no ledger row, an attended one's, is never killed here. After the exits,
`write_admission_stalls`: each ticket of the slot ledger's queue waiting longer than `runtime.act-ceiling` with no
reservation released in that time gets one `stall` line, `waited=<s>` and `holders=<act>+<act>`, and one printed
`admission — stalled · waited <s> · holders <acts>`. `hand_over(slug, act)`, the `hand-over` outcome the wait sweep
runs past the hold ceiling on the holding node, releases with no `--as` the build lease and each unit lease of the
build `--claims` lists under this node's fleet tag, raises the owner item `hold-ceiling` keyed by the act, journals
`stall` with `reason=hold-ceiling` and prints `hand-over — <slug> · <n> lease(s) released · owner item <id>`; the
supervisor's next fence read finds its lease `released` and exits.

A LAUNCH (S4): the instance key live already is refused and journaled; else the workspace from
`workspace.allocate_workspace`, then `write_act_binding`, the mint-and-bind step the hosted driver's `run.py
--host-act` calls too (TOOL-dWellOiledMachine-25 S5): the argv and env from `act.build_act_launch` (the work
order's `epoch` the lease epoch), the act's named call through `act_binding.write_named_call`, the binding through
`bindings.sh write_binding`; then `--max-turns` from RESUME_TURNS appended, the session
started detached in the workspace, its pid appended to the slug's process ledger `<git-common-dir>/unattended/
<slug>.procs` in `write_proc_record`'s line shape, and `act-launch` journaled with `act`, `key`, `epoch`, `pid`
and `image`. A refused launch journals `refusal`, `act=none` where no act was minted.

A RELAUNCH (S5) reads `runtime.relaunch` through the policy kit's `get`: `fresh` a new act, `resume`
`build_act_launch(..., resume=<the dead act's session>)`; `get`'s exit 2 journals `relaunch` with
`refused · runtime.relaunch` and its stderr line. Relaunches of one instance key stop at RESUME_ATTEMPTS, counted
over its life by the progress ledger (TOOL-dWellOiledMachine-46 S5): its `relaunch` rows since its last `new: yes`
row, so only a new witness resets the count and a transcript entry resets nothing. Past it `cap reached`, and the
instance is routed to its producer (`progress.route_to_producer`), never parked. A key whose relaunch was refused
or capped, or whose instance was routed, launches nothing more. RESUME_ATTEMPTS and RESUME_TURNS ride the
environment the tick starts this process with, the values its `read_bound_key` read, else the tick's kit defaults.

THE PROGRESS LEDGER (TOOL-dWellOiledMachine-46, `progress.py`): each act's exit, and each reap at the act ceiling,
appends one row through `progress.record_progress`: the newest commit since its launch carrying a `Gov-Transition`
trailer naming this build as its `witness`, the workspace's tip as its `unit-commit` where the exit reads
`witness=ok`, the digest of its result's `structured_output.findings`, the `rule` of a `refused` one, and an open
wait of the build inside its deadline. An instance reaped twice with no `new: yes` row between is routed to its
producer and launches nothing more. THE LEASE RENEWS ONLY ON PROGRESS (S8): at each `new: yes` row the supervisor
runs `unattended.sh --lease renew build <slug> --witness <that row's commit>`, and while an open wait of the build is
inside its deadline, `--witness <its declaration commit>` at most once per `progress.WAIT_RENEW_SECONDS`; its beat,
`--beat`, renews only on a new transition, so a holder active with no witness loses its lease past
`leases.expiry-hours`.

THE SLOTS (TOOL-dWellOiledMachine-9, `slots.py`): before each launch, a relaunch's too, the stale slots are
reaped and the act's agents reserved against `runtime.agents-in-flight`, its size the largest stage `cap` of the
workflows `handoff.py stage-rows` prints for the script its position item names, narrowed to the item's
`workflow`, and 1, the headless form, for an item naming no script; `ttl` three beats. A short reserve launches
nothing that beat, printing `slots — <slug> · short · <i> in flight · <r> reserved · need <n> · limit <k>`. Once
the session starts each slot holds the act as its owner and run and the session's pid, and `act-launch` carries
`slots=<n>` and `res=<id>`, which the tick's reconcile reads to rebuild an adopted act's slots or release a killed
one's. Each beat rewrites the heartbeat of every reservation held; an `act-exit` and the fence release them. An
adopted act's reservation is `slots.set_adopted_slots`', the reconcile's slots beaten, else rebuilt.

THE ADMISSION QUEUE (TOOL-dWellOiledMachine-45 S6): the reservation is asked through `admission.admit` with no
wait, under owner and run `act:pending`. Held, the beat prints I24's notice and the short line and keeps the
ticket by the item's instance key, handing it back to `admit` at the next beat, so the act keeps its place; a
kept ticket whose key no beat asks for again is dropped at that beat's end. An act whose size passes the limit is
short at once and takes no ticket, since it would hold the queue's head forever.

THE EXECUTOR (S5): `serve --session <id>`, its pid file `<git-common-dir>/gov/supervisors/session-<id>.pid`,
started by the in-flight ledger's hold where no live one is (`add_session_executor`). Each beat of
ADMIT_POLL_SECONDS it asks, in queue order, for each ticket of its session the hook handed under
`<git-common-dir>/gov/admission/handed/`, through `admit` with that ticket; admitted, it launches the call as one
act session: an `Agent` call a work order whose `role` is its `subagent_type` and whose text is its `prompt`, a
`Workflow` call one of its `scriptPath` and its clamped size, its role its `args.role`. At the act's exit it writes
the result's `structured_output`, else its `result`, or the failure, as the ticket's return, and releases the
reservation. It prints I24's notice while a ticket waits and exits after EXECUTOR_IDLE_SECONDS with none.

THE RETURN STORE (TOOL-dWellOiledMachine-8 S7, `returns.py`): each launch's environment carries GOV_RETURN_KEY,
`returns.derive_return_key` of the instance key and the work order's `task-sha`, journaled as `returns=` on its
`act-launch` line; a `fresh` relaunch hands `returns.read_returns(<key>)` to the act as its harness args' `returns`,
so it re-pays only the sites with no return; a `headless` act's `structured_output` is persisted as site
`headless`; and an `act-exit` with `witness=ok` clears the key's directory.

WHAT IT DOES NOT CHECK: the work order's text, a fixed sentence naming the item until dBoundRoles' renderer lands;
that a supervisor's act runs its item's `script`, since it is headless and its named call names none, while its
slots are sized from that script's largest stage, which over-reserves and never under-reserves; the
slots of an act whose supervisor exited 0 on an ended lease, reaped once their `ttl` passes; a lease write lost at the
hand-over, which prints its line while the wait stays `raised`; that an adopted act's exit code is known: an adopted session's exit reads its
result line alone. A command item runs inline, so a beat waits on it at most COMMAND_BOUND seconds. The fixture's
binding write and workspace are recorded stand-ins: `bindings.py` and `workspace.py` grade those writers. The
executor's start: two hooks handing at once may each start one, and both ask for the same ticket, which one wins
and the other reads gone; a `Workflow` call's `args` beyond `role` and `text`, which the in-session act does not
carry; a pid file's pid reused by another process, read as a live executor.
"""
from __future__ import annotations

import contextlib
import datetime
import hashlib
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import act  # noqa: E402
import admission  # noqa: E402
from bindings import FX_REMOTE, remove_tree  # noqa: E402  the fixtures' remote, and the tree removal
import facts  # noqa: E402 - the remote ladder, for an adapter row's {landing}
import hosts  # noqa: E402
import inflight  # noqa: E402
import journal  # noqa: E402
import launch  # noqa: E402
import ledgers  # noqa: E402
import owner_items  # noqa: E402
import points  # noqa: E402
import profile  # noqa: E402 - this node's fleet tag, for the record door's binding writes (992 S3)
import progress  # noqa: E402
import returns  # noqa: E402
import slots  # noqa: E402
import waits  # noqa: E402

SAY = "supervisor"
SUPERVISOR_BEAT_SECONDS = 60   # a sixth of the tick's ten-minute period, so a moved fence is read within a minute
BOUND = 120                    # seconds a sibling kit's verb may take
COMMAND_BOUND = 3600           # seconds a command item may take; the bar is the longest
POINT = "point.command-adapters"
ADAPTER_CLASSES = ("idempotent", "reconcile")
LIVE_STATUSES = ("live", "held")
HARNESS = "claude-code"
RESUME_ATTEMPTS_DEFAULT = 6    # resume-tick.sh's kit defaults
RESUME_TURNS_DEFAULT = 40
LAUNCHED = "launched"
EXECUTOR_IDLE_SECONDS = 300    # the session executor exits once this long with no handed ticket and no act
HOLD_CEILING_KEY = "runtime.hold-ceiling"
HOLD_CEILING_DEFAULT = "6"     # the policy kit's catalogue defaults for runtime.hold-ceiling and runtime.act-ceiling,
ACT_CEILING_DEFAULT = "1.5"    # hours, taken where `get` refuses (TOOL-dWellOiledMachine-47 S1, S4)


# ------------------------------------------------------------------------------------------ small reads
def read_utc_now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def run_git(cwd, *args):
    """-> (rc, stdout stripped) of git in `cwd`."""
    p = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, text=True, encoding="utf-8",
                       errors="replace", stdin=subprocess.DEVNULL, timeout=BOUND)
    return p.returncode, p.stdout.strip()


def resolve_common_dir(repo) -> pathlib.Path:
    rc, out = run_git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if rc or not out:
        raise ValueError(f"{SAY} — refused · {repo} is not a git repository")
    return pathlib.Path(out)


def resolve_pid_path(repo, slug) -> pathlib.Path:
    return resolve_common_dir(repo) / "gov" / "supervisors" / f"{slug}.pid"


def read_pid_image(pid):
    """The image holding `pid`, as the unattended library's `read_pid_image` reads it; None where none."""
    try:
        if os.name == "nt":
            p = subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/NH", "/FO", "CSV"], capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=60)
            row = next((ln for ln in p.stdout.splitlines() if f'"{pid}"' in ln), "")
            return row.split('","')[0].strip('"') or None
        p = subprocess.run(["ps", "-o", "comm=", "-p", str(pid)], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
        return p.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def run_tree_kill(pid):
    """Kill `pid`'s tree: `taskkill /T` on Windows, its process group elsewhere; best-effort."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, timeout=60)
        else:
            import signal
            try:
                os.killpg(int(pid), signal.SIGKILL)
            except OSError:
                os.kill(int(pid), signal.SIGKILL)
    except (OSError, subprocess.SubprocessError, ValueError):
        pass


# ------------------------------------------------------------------------------------------ command adapters
def check_argv(value) -> bool:
    return isinstance(value, list) and bool(value) and all(isinstance(w, str) and w for w in value)


def check_command_adapter_row(row):
    """S8: why `row` is refused, or None: no `class`, another class, a `reconcile` row with no `probe`, a `run`
    or `probe` that is no argv, or `commands` that is no list of names."""
    cls = row.get("class")
    if cls is None:
        return "no class"
    if cls not in ADAPTER_CLASSES:
        return f"class {cls!r} is none of {', '.join(ADAPTER_CLASSES)}"
    if not check_argv(row.get("run")):
        return "run is not an argv"
    if cls == "reconcile" and "probe" not in row:
        return "a reconcile row with no probe"
    if "probe" in row and not check_argv(row["probe"]):
        return "probe is not an argv"
    if not check_argv(row.get("commands")):
        return "commands is not a list of command names"
    if any("{tool}" in w for w in row["run"] + row.get("probe", [])) and not (row.get("kit") and row.get("anchor")):
        return "{tool} with no kit and anchor"
    return None


def read_adapter_rows(path=None) -> list:
    """The `[[adapter]]` rows at point.command-adapters; OSError or TOMLDecodeError where unreadable."""
    return [a for a in points.read_points(path)[1] if a.get("point") == POINT]


def check_adapters(path) -> int:
    shown = pathlib.Path(path).as_posix()
    try:
        rows = read_adapter_rows(path)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"{SAY}: {shown} is unreadable: {exc}", file=sys.stderr)
        return 2
    if not rows:   # an empty population is no pass
        print(f"{SAY}: {shown} holds no [[adapter]] at {POINT}", file=sys.stderr)
        return 2
    refused = 0
    for row in rows:
        why = check_command_adapter_row(row)
        if why:
            refused += 1
            print(f"{SAY}: {shown} · {POINT}/{row.get('name')} · {why}")
    print(f"{SAY}: {len(rows)} command adapter row(s), {refused} refused")
    return 1 if refused else 0


def render_adapter_argv(argv, row, here, repo, slug=""):
    """`argv` with `{python}`, `{prefix}`, `{tool}`, `{landing}` and `{slug}` filled; LookupError where `{tool}`'s kit does not
    resolve, or where it names a build and `slug` is none (DEPL-dShippedRelease-4 S14): an unfilled token is an item run on no
    build. `{landing}` is the tracking ref of the branch the remote ladder observes in `repo`; where the ladder refuses or
    observes none it is a ref git refuses, so a probe over it answers "not landed" (TOOL-aNamedLanding-1)."""
    subs = {"{python}": sys.executable, "{prefix}": str(pathlib.Path(here).parent), "{slug}": slug}
    if not slug and any("{slug}" in w for w in argv):
        raise LookupError(f"the row {row.get('name')} names a build and none was given")
    if any("{tool}" in w for w in argv):
        subs["{tool}"] = str(launch.resolve_kit_dir(row["kit"], row["anchor"], here) / row["anchor"])
    if any("{landing}" in w for w in argv):
        remote, _branch, observed, _refusal = facts.resolve_remote(repo)
        subs["{landing}"] = f"refs/remotes/{remote}/{observed}"
    out = []
    for word in argv:
        for k, v in subs.items():
            word = word.replace(k, v)
        out.append(word)
    return out


def run_command_item(row, here, repo, args=(), slug=""):
    """S8: one command item of the build `slug` through its row -> (`witnessed` or `ran`, exit). A `reconcile` row's probe runs first,
    and its exit 0 is the landed effect, recorded as the item's witness and not run again."""
    if check_command_adapter_row(row):
        raise ValueError(f"{SAY} — refused · {POINT}/{row.get('name')} · {check_command_adapter_row(row)}")
    if row["class"] == "reconcile":
        p = subprocess.run(render_adapter_argv(row["probe"], row, here, repo, slug), cwd=str(repo), stdin=subprocess.DEVNULL,
                           capture_output=True, timeout=BOUND)
        if p.returncode == 0:
            return "witnessed", 0
    argv = render_adapter_argv(row["run"], row, here, repo, slug) + [str(a) for a in args]
    if argv[0] == "bash":
        argv[0] = hosts.resolve_bash(argv[1] if len(argv) > 1 else "")
    p = subprocess.run(argv, cwd=str(repo), stdin=subprocess.DEVNULL, capture_output=True, timeout=COMMAND_BOUND)
    return "ran", p.returncode


# ------------------------------------------------------------------------------------------ actor kinds
ACTOR_POINT = "point.actor-kinds"
# TOOL-dWellOiledMachine-25 S6: what the supervisor, the only driver, does with an item each kind names.
ACTOR_HANDLERS = {
    "role": "a role act launched (S4)",
    "command": "a command item run through its adapter row (S8)",
    "executor": "a command item run through its adapter row (S8)",
    "hook": "held, asked again at the next beat: a hook's witness arrives with its event",
    "owner": "held, asked again at the next beat: an owner item is raised by TOOL-dWellOiledMachine-48",
}


def check_actor_handler(kind):
    """S6: the supervisor's handler of actor kind `kind`, or None where it has none, which refuses the answer."""
    return ACTOR_HANDLERS.get(kind)


def check_actors(path) -> int:
    """`--check-actors`: one line per kind of the `kinds` the `point.actor-kinds` row of `path` declares, its
    handler or `no handler` -> 0 · 1 a kind with no handler · 2 unread or no kind declared."""
    shown = pathlib.Path(path).as_posix()
    try:
        row = next((p for p in points.read_points(path)[0] if p.get("name") == ACTOR_POINT), None)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        print(f"{SAY}: {shown} is unreadable: {exc}", file=sys.stderr)
        return 2
    kinds = (row or {}).get("kinds")
    if not (isinstance(kinds, list) and kinds and all(isinstance(k, str) and k for k in kinds)):
        print(f"{SAY}: {shown} declares no kinds at {ACTOR_POINT}", file=sys.stderr)   # an empty population
        return 2
    missing = [k for k in kinds if check_actor_handler(k) is None]
    for k in kinds:
        print(f"{SAY}: actor {k} · {check_actor_handler(k) or 'no handler'}")
    print(f"{SAY}: {len(kinds)} actor kind(s), {len(missing)} with no handler{': ' + ', '.join(missing) if missing else ''}")
    return 1 if missing else 0


# ------------------------------------------------------------------------------------------ sibling kits
def run_kit_tool(here, home, anchor, args, cwd, env=None):
    """A sibling kit's verb as a bounded process -> (rc, stdout, stderr); rc 2 naming why where it cannot run."""
    try:
        path = launch.resolve_kit_dir(home, anchor, here) / anchor
    except LookupError as exc:
        return 2, "", str(exc)
    head = [hosts.resolve_bash(str(path)), str(path)] if anchor.endswith(".sh") else [sys.executable, str(path)]
    try:
        p = subprocess.run(head + [str(a) for a in args], cwd=str(cwd), capture_output=True, text=True,
                           encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=BOUND, env=env)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 2, "", f"{type(exc).__name__}: {exc}"
    return p.returncode, p.stdout, p.stderr


def read_build_lease(here, repo, slug):
    """S7: {"fleet", "status", "epoch"} of the build lease of `slug`; {} where the remote holds none; None unread."""
    rc, out, _err = run_kit_tool(here, "unattended", "unattended.sh", ["--claims"], repo)
    if rc:
        return None
    row = next((ln.split("\t") for ln in out.splitlines() if ln.split("\t")[0] == slug), None)
    if row is None or len(row) < 3:
        return {}
    rc, out, _err = run_kit_tool(here, "unattended", "unattended.sh", ["--lease", "status", "build", slug], repo)
    fields = out.strip().split("\t")
    if rc or len(fields) < 6 or not fields[5].isdigit():
        return None
    return {"fleet": row[1], "status": row[2], "epoch": int(fields[5])}


def read_ceiling_hours(here, repo, key, default):
    """`key`, a ceiling in hours, through the policy kit's `get` as a bounded process -> (hours, its text); a
    refusal, or a value that is no number, takes `default`, its line printed."""
    rc, out, err = run_kit_tool(here, "policy", "policy.py", ["get", key], repo)
    try:
        return float(out.strip()), out.strip()
    except ValueError:
        why = (err.strip().splitlines() or [f"exit {rc}, printing {out.strip()[:40]!r}"])[-1] if rc else \
            f"it reads {out.strip()[:40]!r}"
        print(f"{SAY} — {key} unread, so its catalogue default {default} holds · {why}"[:400], flush=True)
        return float(default), default


def hand_over(slug, act, repo=None):
    """TOOL-dWellOiledMachine-47 S2, the `hand-over` outcome a `limit-hold` wait raises past `runtime.hold-ceiling`
    on its holding node: the build lease and every unit lease of `slug` that `--claims` lists live or held under
    this node's fleet tag released with no `--as`, so their status reads `released` and a node with quota takes them
    over; then one owner item `hold-ceiling` keyed by `act`; then the `stall` journal line `reason=hold-ceiling`.
    Prints `hand-over — <slug> · <n> lease(s) released · owner item <id>` -> 0, or 2 where the node or the claims
    did not read."""
    repo = pathlib.Path(repo or os.getcwd())
    try:
        tag = waits.read_node(repo, [])
    except waits.Refused as exc:
        print(f"hand-over — {slug} · not run · this node's fleet tag is unread · {exc}", flush=True)
        return 2
    rc, out = owner_items.run_driver(repo, "--claims")
    if rc != 0:
        print(f"hand-over — {slug} · not run · --claims exited {rc} · {owner_items.read_last_line(out)}", flush=True)
        return 2
    leases = []
    for cells in (ln.split("\t") for ln in out.splitlines()):
        if len(cells) < 3 or cells[1] != tag or cells[2] not in LIVE_STATUSES:
            continue
        if cells[0] == slug:
            leases.insert(0, ("build", slug))
        elif cells[0].startswith(f"{slug}/unit/"):   # a unit lease's row is named <slug>/unit/<id>
            leases.append(("unit", slug, cells[0][len(slug) + len("/unit/"):]))
    released = 0
    for lease in leases:
        rc, said = owner_items.run_driver(repo, "--lease", "release", *lease)
        print(owner_items.read_last_line(said), flush=True)
        released += rc == 0
    said = io.StringIO()
    try:
        with contextlib.chdir(repo), contextlib.redirect_stdout(said):
            owner_items.raise_owner_item("hold-ceiling", slug, ["resume", "withdraw"], "resume", key=act)
    except owner_items.Refused as exc:
        said.write(f"{owner_items.SAY} — refused · {exc}\n")
    print(said.getvalue(), end="", flush=True)
    m = re.search(r"^mail — posted ([0-9a-f]{12})|already open · ([0-9a-f]{12})", said.getvalue(), re.M)
    try:
        journal.write_journal_line("stall", {"act": act or "none", "slug": slug, "reason": "hold-ceiling"}, root=repo)
    except (OSError, ValueError) as exc:
        print(f"{SAY} — {slug} · journal refused · stall · {exc}", flush=True)
    print(f"hand-over — {slug} · {released} lease(s) released · owner item {(m[1] or m[2]) if m else 'none'}",
          flush=True)
    return 0


def read_last_result(path):
    """The last stdout line of an act session that parses as a JSON object, or None."""
    try:
        text = pathlib.Path(path).read_bytes().decode("utf-8", "replace")
    except OSError:
        return None
    for line in reversed(text.splitlines()):
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if isinstance(obj, dict):
            return obj
    return None


def check_relaunch_due(rc, result) -> bool:
    """S5: an act that exited non-zero, as an error, or at `--max-turns`; an adopted act, whose exit is unknown,
    when it left no result."""
    if isinstance(result, dict) and (result.get("is_error") is True or result.get("subtype") == "error_max_turns"):
        return True
    if rc is None:
        return not isinstance(result, dict)
    return rc != 0


def check_commit_witnessed(repo, sha) -> bool:
    """A commit is witnessed where `commit-witness.log` holds a `commit-msg` line naming its tree's first 8 digits."""
    rc, tree = run_git(repo, "rev-parse", f"{sha}^{{tree}}")
    try:
        log = (resolve_common_dir(repo) / "gov" / "commit-witness.log").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    return not rc and any(ln.split()[1:3] == ["commit-msg", tree[:8]] for ln in log.splitlines() if len(ln.split()) >= 3)


def read_journal_fields(repo, slug, cls):
    """The fields of every runtime journal line of class `cls` naming `slug`, in file order."""
    path = journal.resolve_journal_root(repo) / journal.PRODUCER_FILES["runtime"]
    return [ln.fields for ln in journal.read_journal(path).lines
            if ln.fields.get("class") == cls and ln.fields.get("slug") == slug]


def write_binding_sh(here, cwd, act_id, epoch, node, task, digest=""):
    """The act's binding through this kit's `bindings.sh write_binding` -> (rc, its line)."""
    sh = pathlib.Path(here) / "bindings.sh"
    args = [str(act_id), str(epoch), str(node), str(task)] + ([digest] if digest else [])
    # TOOL-dWellOiledMachine-992 S3 (§8 F1): the record door and this node's fleet tag, which bindings.sh, importing
    # no sibling kit, cannot find itself; a door that does not resolve is left unset, refused `door — not wired`.
    env = dict(os.environ, GOV_DOOR_NODE=profile.resolve_repo_fleet_tag(cwd))
    try:
        env["GOV_DOOR_SCRIPT"] = (launch.resolve_kit_dir("memory-tree", "gov_record.py", here) / "gov_record.py").as_posix()
    except LookupError:
        env.pop("GOV_DOOR_SCRIPT", None)
    try:
        # `/`-separated: bindings.sh finds its own directory by the last `/` of its path, which a `\` path lacks
        p = subprocess.run([hosts.resolve_bash(str(sh)), sh.as_posix(), "write_binding", *args], cwd=str(cwd),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=BOUND, env=env)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 2, f"{type(exc).__name__}: {exc}"
    return p.returncode, (p.stdout.strip().splitlines() or [p.stderr.strip()[-200:]])[-1]


class BindingRefused(ValueError):
    """The act was minted and its binding was not written; `act` names the act."""

    def __init__(self, act_id, why, line=""):
        super().__init__(why)
        self.act = act_id
        self.line = line   # bindings.sh's own line, its GOVREF_WHY


def write_act_binding(slug, answer, epoch, repo, here=HERE, kept=None, resume=None, writer=None,
                      hosted=False) -> dict:
    """The mint-and-bind step of a launch (S4), its two callers the supervisor's launch and the hosted driver's
    `run.py --host-act` (TOOL-dWellOiledMachine-25 S5): for `answer`, the `next` item of an `act` answer, the work
    order at `epoch`, the act minted through `act.build_act_launch` in `repo`, its named call through
    `act_binding.write_named_call` and its binding through `bindings.sh write_binding`, `writer` a stand-in for it
    -> {"act", "argv", "env", "backend", "rkey", "args"}, `args` the harness args with `act` set. A refusal before
    the act is minted raises as its writer raised; a binding not written raises BindingRefused naming the act.
    `kept`, a fresh relaunch's `{label: return}` map, rides the work order as `returns` (TOOL-dWellOiledMachine-8
    S7); `resume` a dead act's session. The answer's `allow`, the shell commands the item declares, rides the work
    order of either path (TOOL-dWellOiledMachine-1001 S4). `hosted` adds the item's `script` and `workflow` too, so
    the named call names the Workflow the owner's session calls; a supervisor's act is headless and names none."""
    repo = pathlib.Path(repo)
    key, item = answer["key"], answer.get("item") or "none"
    unit, role = answer.get("unit") or "none", str(answer.get("actor") or "")[len("role:"):]
    text = f"Act on {item} of build {slug} for unit {unit}, as the role {role}."
    task = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
    order = {"role": role, "fan": 1, "text": text, "key": key, "task-sha": task, "epoch": str(epoch)}
    if answer.get("allow"):
        order["allow"] = answer["allow"]
    if hosted:
        order.update({k: answer[k] for k in ("script", "workflow") if answer.get(k)})
    if kept is not None:
        order["returns"] = kept
    rkey = returns.derive_return_key(key, task)
    argv, env, backend, act_id = act.build_act_launch(item, order, HARNESS, dict(os.environ), repo=repo, resume=resume)
    import act_binding   # TOOL-dWellOiledMachine-7 S1: the one call the act names, before its session starts
    args = act_binding.write_named_call(act_id, slug, dict(order, item=item), repo, here)
    rec = act.read_act(act_id, repo) or {}
    digest = ""
    if run_kit_tool(here, "policy", "policy.py", ["get", "trace.identity"], repo)[1].strip() == "salted":
        import commit_keys
        try:
            digest = commit_keys.derive_session_digest(rec.get("session"), repo)
        except LookupError:
            digest = ""
    brc, bline = (writer or (lambda *a: write_binding_sh(here, repo, *a)))(act_id, epoch, rec.get("node") or "none",
                                                                          task, digest)
    if brc != 0:
        raise BindingRefused(act_id, f"binding not written · {bline}", bline)
    return {"act": act_id, "argv": argv, "env": dict(env, GOV_RETURN_KEY=rkey), "backend": backend, "rkey": rkey,
            "args": args}


def build_act_process(argv, env, ws, out):
    """An act session started detached in `ws`, its stdout and stderr into `out` -> the process."""
    exe = shutil.which(argv[0], path=env.get("PATH")) or argv[0]   # a `.cmd` shim resolves through PATHEXT
    flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0) if os.name == "nt" else 0
    with open(out, "wb") as fh:
        return subprocess.Popen([exe, *argv[1:]], cwd=str(ws), env=env, stdin=subprocess.DEVNULL, stdout=fh,
                                stderr=subprocess.STDOUT, start_new_session=os.name != "nt", creationflags=flags)


# ------------------------------------------------------------------------------------------ the session executor
def add_session_executor(repo, sid, here=HERE) -> int:
    """TOOL-dWellOiledMachine-45 S4: this session's executor, started detached where no live one holds its pid
    file -> its pid."""
    path = resolve_pid_path(repo, f"session-{sid}")
    head = slots.read_slot_file(path.parent, path.name).split(" ")[0]
    if head.isdigit() and act.check_alive(int(head)):
        return int(head)
    path.parent.mkdir(parents=True, exist_ok=True)
    flags = (getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0) | getattr(subprocess, "DETACHED_PROCESS", 0)) \
        if os.name == "nt" else 0
    with open(path.with_suffix(".log"), "ab") as log:
        proc = subprocess.Popen([sys.executable, str(pathlib.Path(here) / "supervise.py"), "serve", "--session", sid],
                                cwd=str(repo), stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                                start_new_session=os.name != "nt", creationflags=flags)
    return proc.pid


def build_handed_act(repo, payload, size, ticket):
    """S5: the handed call as one act session, started -> (process, its output file). LaunchRefused where its
    work order cannot be built: a `Workflow` call whose `args` name no `role`, or a role `launch_act` refuses."""
    inputs = payload.get("tool_input") if isinstance(payload.get("tool_input"), dict) else {}
    if payload.get("tool_name") == "Agent":
        order = {"role": str(inputs.get("subagent_type") or "general-purpose"), "fan": 1,
                 "text": str(inputs.get("prompt") or "")}
    else:
        args = inputs.get("args") if isinstance(inputs.get("args"), dict) else {}
        if not isinstance(args.get("role"), str) or not args["role"]:
            raise launch.LaunchRefused("launch — refused · a Workflow call's args name no role for its act")
        order = {"role": args["role"], "fan": int(size), "script": str(inputs.get("scriptPath") or ""),
                 "text": args["text"] if isinstance(args.get("text"), str) else json.dumps(args)}
    order["key"] = f"admission.{ticket}"
    argv, env, _backend, act_id = act.build_act_launch(f"item.admission.{payload.get('tool_name')}", order, HARNESS,
                                                       dict(os.environ), repo=repo)
    out = act.resolve_acts_dir(repo) / f"{act_id}.out"
    return build_act_process(argv, env, repo, out), out


def run_serve(repo, sid, here=HERE, start=None) -> int:
    """S5: the session executor: each handed ticket of session `sid`, in queue order, asked for through `admit` with
    that ticket and launched once admitted; each act's return written at its exit -> 0 once idle EXECUTOR_IDLE_SECONDS,
    or where another live executor holds the pid file."""
    start = start or build_handed_act
    ledger, owner = slots.resolve_ledger(repo), f"session:{sid}"
    path = resolve_pid_path(repo, f"session-{sid}")
    head = slots.read_slot_file(path.parent, path.name).split(" ")[0]
    if head.isdigit() and int(head) != os.getpid() and act.check_alive(int(head)):
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{os.getpid()} {read_utc_now()} {read_pid_image(os.getpid()) or 'python'}\n", encoding="utf-8",
                    newline="\n")
    running, said, idle = {}, set(), time.monotonic()
    try:
        while True:
            for t, (proc, res, out) in list(running.items()):
                if proc.poll() is None:
                    continue
                del running[t]
                slots.remove_reservation(ledger, res)
                result = read_last_result(out) or {}
                value = result.get("structured_output") or result.get("result")
                doc = {"outcome": "return", "return": value} if proc.returncode == 0 and value not in (None, "", {}) \
                    else {"outcome": "failed", "reason": f"its act exited {proc.returncode} with no return"}
                admission.write_handed_return(ledger, t, doc)
            waiting = [q for q in slots.read_queue(ledger) if q.get("owner") == owner and q["ticket"] not in running
                       and admission.read_handed_file(ledger, f"{q['ticket']}.json") is not None]
            for q in waiting:
                t, handed = q["ticket"], admission.read_handed_file(ledger, f"{q['ticket']}.json")
                payload = handed.get("payload") if isinstance(handed.get("payload"), dict) else {}
                call = {"kind": q.get("kind") or "agent", "owner": owner, "run": q.get("run") or f"call:{t}",
                        "ttl": slots.SESSION_SLOT_TTL, "origin": "executor", "payload": payload, "repo": repo,
                        "here": here, "pid": os.getpid()}
                outcome, got = admission.admit(call, q.get("size") or 1, wait_s=0, ticket=t)
                if outcome == "held":
                    if t not in said:
                        said.add(t)
                        print(inflight.render_admission_notice(ledger, slots.read_slot_limit(repo, here)), flush=True)
                    break
                if outcome == "gone":
                    admission.write_handed_return(ledger, t, {"outcome": "failed", "reason": "its ticket was cleared"})
                    continue
                inflight.write_reservation_fields(ledger, got, handed.get("fields") or {})
                size = sum(1 for _k, d in slots.read_slot_dirs(ledger) if slots.read_slot_file(d, "res") == got)
                try:
                    proc, out = start(repo, payload, size, t)
                except Exception as exc:  # noqa: BLE001 — every refusal is the ticket's failure
                    slots.remove_reservation(ledger, got)
                    admission.write_handed_return(ledger, t, {"outcome": "failed", "reason": str(exc)[:400]})
                    continue
                running[t] = (proc, got, out)
            if running or waiting:
                idle = time.monotonic()
            elif time.monotonic() - idle > EXECUTOR_IDLE_SECONDS:
                return 0
            time.sleep(admission.ADMIT_POLL_SECONDS)
    finally:
        if slots.read_slot_file(path.parent, path.name).split(" ")[0] == str(os.getpid()):
            path.unlink(missing_ok=True)


# ------------------------------------------------------------------------------------------ the supervisor
class Supervisor:
    """One build lease's supervisor. `run_beat()` is one beat: None to go on, 0 the lease ended, 3 fenced."""

    def __init__(self, repo, slug, epoch, adopt=(), here=HERE):
        self.repo, self.slug, self.epoch, self.here = pathlib.Path(repo), slug, int(epoch), pathlib.Path(here)
        self.acts, self.pending, self.fleet, self.held_reset = {}, [], None, None
        self.tickets, self.asked = {}, set()   # TOOL-dWellOiledMachine-45 S6: {instance key: kept ticket}
        # TOOL-dWellOiledMachine-47: the limit-hold wait's record id while one is declared (S1); per waiting ticket,
        # the reservations seen and when one last left (S5); the invalid-input paths raised (S8)
        self.held_act, self.watched, self.inputs = None, {}, set()
        self.wait_renewed = 0.0   # TOOL-dWellOiledMachine-46 S8: when an open wait last renewed the build lease
        self.announcing = None    # TOOL-dWellOiledMachine-26 S5: the last beat's `announce` membership, None unread
        self.attempts = int(os.environ.get("RESUME_ATTEMPTS") or RESUME_ATTEMPTS_DEFAULT)
        self.turns = int(os.environ.get("RESUME_TURNS") or RESUME_TURNS_DEFAULT)
        self.allocate = None          # the fixture's stand-in, else workspace.allocate_workspace
        self.write_binding = None     # the fixture's stand-in, else write_binding_sh
        self.ledger = slots.resolve_ledger(self.repo)
        launches = {f.get("act"): f for f in self.read_journal_fields("act-launch")}
        for a in adopt:
            f = launches.get(a)
            if f and str(f.get("pid", "")).isdigit():
                size = int(f["slots"]) if str(f.get("slots", "")).isdigit() and int(f["slots"]) >= 1 else 1
                self.acts[a] = {"key": f.get("key"), "item": f.get("item"), "unit": f.get("unit"),
                                "actor": f.get("actor"), "pid": int(f["pid"]), "proc": None, "out": f.get("out"),
                                "head": f.get("head"), "ws": pathlib.Path(f.get("workspace") or self.repo),
                                "epoch": int(f.get("epoch") or self.epoch), "rkey": f.get("returns"),
                                "backend": f.get("backend"), "script": f.get("script"), "workflow": f.get("workflow"),
                                "res": None}
                try:   # the reconcile's slots beaten, else rebuilt (TOOL-dWellOiledMachine-9 S7)
                    self.acts[a]["res"] = slots.set_adopted_slots(self.ledger, a, size, f["pid"], repo=self.repo,
                                                                  here=self.here)
                except OSError as exc:
                    print(f"slots — {a} · not adopted · {exc}", flush=True)

    # -- the journal
    def write_line(self, cls, **fields):
        fields = {"act": fields.pop("act", None) or "none", "slug": self.slug, **fields}
        try:
            journal.write_journal_line(cls, {k: str(v) for k, v in fields.items()}, root=self.repo)
        except (OSError, ValueError) as exc:
            print(f"{SAY} — {self.slug} · journal refused · {cls} · {exc}", flush=True)

    def read_journal_fields(self, cls):
        return read_journal_fields(self.repo, self.slug, cls)

    def read_blocked_keys(self):
        routed = {r["key"] for r in progress.read_progress(self.slug, self.repo) if r["kind"] == "routed"}
        return routed | {f.get("key") for f in self.read_journal_fields("relaunch") if f.get("outcome") != LAUNCHED}

    # -- process state
    def check_live(self, a) -> bool:
        if a.get("proc") is not None:
            return a["proc"].poll() is None
        return act.check_alive(a["pid"])

    def read_live_act(self, key):
        return next((n for n, a in self.acts.items() if a["key"] == key and self.check_live(a)), None)

    def read_policy(self, key):
        rc, out, err = run_kit_tool(self.here, "policy", "policy.py", ["get", key], self.repo)
        return rc, out.strip(), (err.strip().splitlines() or [f"exit {rc}"])[-1]

    def run_act_kill(self, pid):
        """`reap.py --kill <pid>`, the tree killed and each member proved dead; a refusal there, a missing kit
        included, falls to the tree kill, since a fenced act must not outlive the beat."""
        rc, _out, _err = run_kit_tool(self.here, "process-monitor", "reap.py", ["--kill", pid], self.repo,
                                      env=dict(os.environ, PROCMON_ROOT=str(self.repo)))
        if rc != 0:
            run_tree_kill(pid)

    # -- the pid file
    def write_pid_file(self):
        """Line one `<pid> <start utc> <image>`, the tick's liveness read; line two `epoch <n>`, the epoch this
        node holds, which `act_binding.read_held_epoch` reads (TOOL-dWellOiledMachine-7 S2)."""
        path = resolve_pid_path(self.repo, self.slug)
        path.parent.mkdir(parents=True, exist_ok=True)
        image = read_pid_image(os.getpid()) or pathlib.Path(sys.executable).name
        path.write_text(f"{os.getpid()} {read_utc_now()} {image}\nepoch {self.epoch}\n", encoding="utf-8", newline="\n")

    def remove_pid_file(self):
        try:
            resolve_pid_path(self.repo, self.slug).unlink(missing_ok=True)
        except (OSError, ValueError):
            pass

    # -- one beat
    def run_beat(self):
        self.asked, self.ceiling = set(), None
        for a in self.acts.values():   # first, so an unread fence does not age a live act's slots
            if a.get("res"):
                slots.write_heartbeat(self.ledger, a["res"])
        lease = read_build_lease(self.here, self.repo, self.slug)
        if lease is None:
            print(f"{SAY} — {self.slug} · fence unread · nothing launched this beat", flush=True)
            return None
        if not lease or lease["status"] not in LIVE_STATUSES:
            print(f"{SAY} — {self.slug} · lease ended · exit", flush=True)
            self.remove_pid_file()
            return 0
        self.fleet = self.fleet or lease["fleet"]
        if lease["epoch"] > self.epoch or lease["fleet"] != self.fleet:
            return self.run_fence(lease)
        self.reap_past_ceiling()
        self.run_exits()
        self.write_admission_stalls()
        self.write_wait_renewal()
        if lease["status"] == "held":
            print(f"{SAY} — {self.slug} · held · nothing launched", flush=True)
        elif not self.check_limit_hold():
            relaunched = set()
            for a in self.pending[:]:
                self.pending.remove(a)
                self.run_relaunch(a)
                relaunched.add(a["key"])
            self.run_position(skip=relaunched)
        self.remove_kept_tickets()
        rc, out, _err = run_kit_tool(self.here, "unattended", "unattended.sh", ["--beat", self.slug], self.repo)
        line = next((ln for ln in out.splitlines() if ln.startswith("unattended: beat — ")), f"no beat line, exit {rc}")
        print(f"{SAY} — {self.slug} · beat · {line}", flush=True)
        return None

    def remove_kept_tickets(self):
        """TOOL-dWellOiledMachine-45 S6: drop each kept ticket whose instance key this beat did not ask for, so no
        ticket of an item the position moved past holds a place in the queue."""
        for key in [k for k in self.tickets if k not in self.asked]:
            slots.remove_ticket(self.ledger, self.tickets.pop(key))

    def read_act_ceiling(self):
        """`runtime.act-ceiling` in seconds, read once a beat (TOOL-dWellOiledMachine-47 S4, S5)."""
        if self.ceiling is None:
            self.ceiling = read_ceiling_hours(self.here, self.repo, "runtime.act-ceiling", ACT_CEILING_DEFAULT)[0] * 3600
        return self.ceiling

    def read_ledger_pids(self):
        """The pids of the slug's process ledger, `write_proc_record`'s first field."""
        try:
            common_git_dir = resolve_common_dir(self.repo)  # the git dir's unattended/ sidecar, not a kit path
            text = (common_git_dir / "unattended" / f"{self.slug}.procs").read_text(
                encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            return set()
        return {ln.split(" ", 1)[0] for ln in text.splitlines() if ln.strip()}

    def reap_past_ceiling(self):
        """TOOL-dWellOiledMachine-47 S4: each act session this supervisor launched or adopted, its pid a row of the
        slug's process ledger, alive longer than `runtime.act-ceiling` since its `act-launch` line's `utc`, killed
        through `reap.py --kill` and journaled `act-killed` with `reason=act-ceiling`; its slots leave through the
        release at its exit. A session with no ledger row is never killed here -> the acts killed."""
        if not self.acts:
            return []
        rows, now = self.read_ledger_pids(), datetime.datetime.now(datetime.timezone.utc)
        launched = {f.get("act"): f.get("utc") for f in self.read_journal_fields("act-launch")}
        killed = []
        for name, a in list(self.acts.items()):
            if str(a["pid"]) not in rows or not self.check_live(a):
                continue
            try:
                at = datetime.datetime.strptime(str(launched.get(name)), "%Y-%m-%dT%H:%M:%SZ").replace(
                    tzinfo=datetime.timezone.utc)
            except ValueError:   # no act-launch line reads: its age is unknown, so it is not judged
                continue
            age = int((now - at).total_seconds())
            if age <= self.read_act_ceiling():
                continue
            self.run_act_kill(a["pid"])
            self.write_line("act-killed", act=name, key=a["key"], pid=a["pid"], reason="act-ceiling", age=age)
            print(f"{SAY} — {self.slug} · act-killed · {name} · act-ceiling · {age}s", flush=True)
            killed.append(name)
            # TOOL-dWellOiledMachine-46 S6: the reap counted, and a second one with no progress between routed
            wait = progress.read_open_wait(self.slug, self.repo)
            progress.record_progress(self.slug, a["key"], name, "reap", {"wait": wait["id"] if wait else "-"}, self.repo)
            rows = progress.read_progress(self.slug, self.repo)
            if progress.check_reaped_twice(rows, a["key"]) and not progress.check_routed(rows, a["key"]):
                progress.route_to_producer(self.slug, a["key"], "reaped-twice", self.repo)
        return killed

    def write_admission_stalls(self):
        """TOOL-dWellOiledMachine-47 S5: each waiting ticket of the slot ledger's queue, the tickets `admission.py
        status` lists, waiting longer than `runtime.act-ceiling` on this node's clock with no reservation of the
        ledger released in that time, gets one `stall` line keyed by its act or session, `waited=<s>` and
        `holders=<act>+<act>`, the acts holding the ledger's slots; a ticket a `stall` line names gets none again
        -> the lines written."""
        queue = slots.read_queue(self.ledger)
        self.watched = {t: v for t, v in self.watched.items() if t in {q["ticket"] for q in queue}}
        if not queue:
            return 0
        dirs = slots.read_slot_dirs(self.ledger)
        held = {slots.read_slot_file(d, "res") for _k, d in dirs} - {""}
        owners = {slots.read_slot_file(d, "owner") for _k, d in dirs}
        holders = "+".join(sorted(o[4:] for o in owners if o.startswith("act:") and o != "act:pending")) or "none"
        said = {f.get("ticket") for f in self.read_journal_fields("stall")}
        now, n = time.time(), 0
        for q in queue:
            t = q["ticket"]
            seen, since = self.watched.get(t, (held, 0.0))
            if seen - held:   # a reservation left since the last beat: the queue moved
                since = now
            self.watched[t] = (held, since)
            waited = int(now - int(t.split("-")[0]) / 1e9)
            if t in said or now - max(since, now - waited) <= self.read_act_ceiling():
                continue
            owner = str(q.get("owner") or "")
            key = {"session": owner[len("session:"):]} if owner.startswith("session:") else {"act": owner[len("act:"):]}
            self.write_line("stall", **key, ticket=t, waited=waited, holders=holders, reason="admission")
            print(f"admission — stalled · waited {waited} · holders {holders}", flush=True)
            n += 1
        return n

    def run_fence(self, lease):
        for name, a in list(self.acts.items()):
            if self.check_live(a):
                self.run_act_kill(a["pid"])
                self.write_line("act-killed", act=name, key=a["key"], pid=a["pid"], reason="fenced",
                                epoch=self.epoch, moved=lease["epoch"])
            if a.get("res"):   # this process exits, so nothing beats a reservation it leaves
                slots.remove_reservation(self.ledger, a["res"])
        self.remove_pid_file()
        print(f"{SAY} — {self.slug} · fenced · epoch {self.epoch} → {lease['epoch']} · fleet {lease['fleet']}", flush=True)
        return 3

    def read_recorder_stall(self):
        """TOOL-dWellOiledMachine-90 S43: the slug's last recorder `stall` line, one carrying `error=`, newer than
        the slug's last cut: an `act-launch` line, a `limit-hold` close (`state=closed`), or the hand-over's `stall`
        line `reason=hold-ceiling`, which raises the item the owner's `resume` answers. An admission stall
        (`reason=admission`) carries no `error=` and is never read. -> its fields, or {} where none."""
        path = journal.resolve_journal_root(self.repo) / journal.PRODUCER_FILES["runtime"]
        last = {}
        for f in (ln.fields for ln in journal.read_journal(path).lines):
            if f.get("slug") != self.slug:
                continue
            cls = f.get("class")
            if cls == "act-launch" or (cls == "limit-hold" and f.get("state") == "closed") or (
                    cls == "stall" and f.get("reason") == "hold-ceiling"):
                last = {}
            elif cls == "stall" and "error" in f:
                last = f
        return last

    def check_limit_hold(self) -> bool:
        """S9: True while the slug's last recorder stall line, `read_recorder_stall`'s, carries a `reset` ahead of
        now: the stall recorder's `extractResetUtc`, the one parser of the StopFailure payload
        (TOOL-dWellOiledMachine-65 S2). `reset=none` holds as a reset at `runtime.hold-ceiling` hours past the
        line's own time, so the hold's hand-over ends it (TOOL-dWellOiledMachine-90 S43); a line with no `reset`, or
        one the recorder's instant does not parse, holds nothing."""
        last = self.read_recorder_stall()
        try:
            reset = datetime.datetime.strptime(last.get("reset", ""), "%Y-%m-%dT%H:%M:%SZ").replace(
                tzinfo=datetime.timezone.utc)
        except ValueError:   # `none`, absent, or not the recorder's instant
            reset = None
        if reset is None and last.get("reset") == "none":
            hours, _text = read_ceiling_hours(self.here, self.repo, HOLD_CEILING_KEY, HOLD_CEILING_DEFAULT)
            reset = datetime.datetime.fromtimestamp(float(last.get("t", 0)) + hours * 3600,
                                                    datetime.timezone.utc).replace(microsecond=0)
        if reset is None or reset <= datetime.datetime.now(datetime.timezone.utc):
            self.set_limit_hold_closed()
            return False
        if reset != self.held_reset:
            self.held_reset = reset
            session = last.get("session", "")
            owner = next((n for n, a in self.acts.items()
                          if (act.read_act(n, a["ws"]) or {}).get("session") == session), None)
            self.write_line("limit-hold", act=owner, session=session, error=last.get("error", "unknown"),
                            reset=reset.strftime("%Y-%m-%dT%H:%M:%SZ"))
            self.write_limit_reading(reset)
            self.write_limit_hold(owner)
        print(f"{SAY} — {self.slug} · limit hold until {reset:%Y-%m-%dT%H:%M:%SZ} · nothing launched", flush=True)
        return True

    def write_limit_hold(self, owner):
        """TOOL-dWellOiledMachine-47 S1: the hold declared once as the wait `limit-hold <act> <slug>`, timed, its
        deadline `runtime.hold-ceiling` hours and its outcome the holder-only `hand-over`, so the sweep on this node
        hands the build's leases over past it; a hold already declared keeps its first deadline."""
        if self.held_act is not None:
            return None
        hours, _text = read_ceiling_hours(self.here, self.repo, HOLD_CEILING_KEY, HOLD_CEILING_DEFAULT)
        record = owner or "none"
        try:
            rc = waits.declare_wait("limit-hold", record, self.slug, "-", int(hours * 3600), outcome="hand-over",
                                    repo=self.repo)
        except waits.Refused as exc:
            print(f"{waits.SAY} — refused · {exc}", flush=True)
            return None
        if rc == 0:
            self.held_act = record
        return rc

    def set_limit_hold_closed(self):
        """TOOL-dWellOiledMachine-47 S1: at the limit's reset, the declared `limit-hold` wait closed by its waiter."""
        if self.held_act is None:
            return None
        try:
            rc = waits.set_wait_closed("limit-hold", self.held_act, self.slug, repo=self.repo)
        except waits.Refused as exc:
            print(f"{waits.SAY} — refused · {exc}", flush=True)
            rc = 2
        # TOOL-dWellOiledMachine-90 S43: the close journaled, the cut `read_recorder_stall` reads past
        self.write_line("limit-hold", act=self.held_act, state="closed")
        self.held_act = self.held_reset = None
        return rc

    def write_limit_reading(self, reset) -> None:
        """TOOL-dWellOiledMachine-53 S8: the act harness's pool read at 0 hours until `reset`, so every project on
        the node stops admitting on it; nothing where the profile names no pool for the harness."""
        try:
            pool = ledgers.resolve_act_pool(self.repo, self.here)
            if pool:
                ledgers.write_plan_reading(pool, 0, "limit-hold", reset)
        except (ledgers.Refused, TimeoutError, OSError) as exc:
            print(f"ledgers — {self.slug} · no limit-hold reading · {exc}"[:400], flush=True)

    def run_position(self, skip=()):
        """The position engine's answer, acted on; a key this beat's relaunch took, or tried, is not launched again."""
        rc, out, err = run_kit_tool(self.here, "loop", "position.py", [self.slug, "--json"], self.repo)
        try:
            pos = json.loads(out) if out.strip() else None
        except ValueError:
            pos = None
        value, begins = self.read_announce_value() if isinstance(pos, dict) else (None, False)
        if begins:   # S5: what comes next, once, before anything runs
            self.write_announce(pos, value, " · begins")
        if isinstance(pos, dict) and pos.get("answer") == "invalid-input":
            return self.write_invalid_input(str(pos.get("reason") or ""))
        if rc or not isinstance(pos, dict):
            print(f"{SAY} — {self.slug} · position unread · {(err.strip() or f'exit {rc}')[-200:]}", flush=True)
            return
        nxt = pos.get("next") if pos.get("answer") == "act" else None
        if not isinstance(nxt, dict) or not nxt.get("key") or nxt["key"] in skip:
            return
        actor = str(nxt.get("actor") or "")
        role = actor.startswith("role:")
        kind, _sep, name = actor.partition(":")
        handler = check_actor_handler(kind)
        if handler is None:   # TOOL-dWellOiledMachine-25 S6: deny by default
            self.write_line("refusal", key=nxt["key"], reason=f"actor kind {kind or 'none'} has no handler"[:400])
            print(f"{SAY} — {self.slug} · actor {actor or 'none'} · refused · no handler · nothing launched", flush=True)
            return
        if value and not begins and (actor.startswith("command:") or role and not self.read_live_act(nxt["key"])
                                     and nxt["key"] not in self.read_blocked_keys()):
            self.write_announce(pos, value)   # S4: before the act it precedes; the beginning's line already did
        if role:
            self.run_launch(nxt)
        elif kind in ("command", "executor"):
            self.run_command(nxt, name)
        else:
            print(f"{SAY} — {self.slug} · actor {actor} · held · {handler}", flush=True)

    def read_announce_value(self):
        """TOOL-dWellOiledMachine-26 S4, S5: `(value, begins)`, the `attendance` value of `breakpoints.py list
        --build <slug>`'s line where its `adds` hold `announce`, else None, and whether attendance begins at
        this beat: the value announces and the beat before it did not, or, where this process read no beat
        yet, the slug's announce log holds no line, so a restart announces no second beginning. A refused
        list prints its refusal and announces nothing."""
        rc, out, err = run_kit_tool(self.here, "loop", "breakpoints.py", ["list", "--build", self.slug], self.repo)
        if rc:
            why = (out.strip().splitlines() or err.strip().splitlines() or [f"exit {rc}"])[-1]
            print(f"{SAY} — {self.slug} · announce unread · {why[-200:]}", flush=True)
            return None, False
        import step   # here and not at the top: step.py imports this module
        value, adds = step.read_attendance_line(out)
        announcing = "announce" in adds
        begins = announcing and (self.announcing is False or self.announcing is None
                                 and step.read_last_announce(self.slug, self.repo) is None)
        self.announcing = announcing
        return (value if announcing else None), begins

    def write_announce(self, pos, value, tail=""):
        """S4: `step.py`'s line for `pos`, `tail` after it, appended to the announce log and printed. An
        announcement never blocks work: a refusal is printed and the act still launches."""
        import step
        try:
            step.write_step_announce(self.slug, step.derive_step_line(self.slug, pos, self.here, self.repo) + tail,
                                     value, self.repo)
        except (step.StepRefused, OSError, ValueError) as exc:
            print(f"{SAY} — {self.slug} · announce refused · {str(exc)[-300:]}", flush=True)

    def write_invalid_input(self, reason):
        """TOOL-dWellOiledMachine-47 S8: the position answered `invalid-input`, so nothing is launched and one owner
        item `invalid-input` keyed by the path its reason names is raised at once, the path printed; the build's
        README where the reason names a README and no path. Raised once a process, the mailbox's duplicate check
        keeping a restarted supervisor's second raise to `already open`."""
        found = re.search(r"(?:[A-Za-z]:)?[A-Za-z0-9_.-]*(?:[/\\][A-Za-z0-9_.-]+)+", reason)
        path = found[0].replace("\\", "/") if found else \
            f"memory/builds/{self.slug}/README.md" if "README" in reason else "none"
        with contextlib.suppress(ValueError, OSError):   # a path inside the clone is named from its top
            path = pathlib.Path(path).resolve().relative_to(self.repo.resolve()).as_posix()
        print(f"{SAY} — {self.slug} · invalid-input · {path} · nothing launched", flush=True)
        if path in self.inputs:
            return None
        try:
            with contextlib.chdir(self.repo):
                rc = owner_items.raise_owner_item("invalid-input", self.slug, ["fix-input"], "fix-input", key=path)
        except owner_items.Refused as exc:
            print(f"{owner_items.SAY} — refused · {exc}", flush=True)
            return None
        if rc == 0:
            self.inputs.add(path)
        return rc

    def run_command(self, nxt, name):
        try:
            row = next((r for r in read_adapter_rows(self.here / "points.toml") if name in (r.get("commands") or [])), None)
        except (OSError, tomllib.TOMLDecodeError) as exc:
            row, name = None, f"{name} · {exc}"
        if row is None:
            print(f"{SAY} — {self.slug} · command {name} · refused · no row at {POINT} serves it", flush=True)
            return None
        try:
            how, rc = run_command_item(row, self.here, self.repo, nxt.get("args") or (), self.slug)
        except (ValueError, LookupError, OSError, subprocess.SubprocessError) as exc:
            print(f"{SAY} — {self.slug} · command {name} · refused · {exc}", flush=True)
            return None
        said = "witnessed by its probe, not run" if how == "witnessed" else f"ran · exit {rc}"
        print(f"{SAY} — {self.slug} · command {name} · {row['name']} · {said} · {nxt.get('item')}", flush=True)
        return how, rc

    def run_launch(self, nxt, resume=None, kept=None):
        """S4: one act session for `nxt`, the position's next item -> the act id, or None where refused. Its
        environment carries GOV_RETURN_KEY, the return store's key of the instance key and work order; `kept`, a
        fresh relaunch's `{label: return}` map, rides the work order as the harness args' `returns`
        (TOOL-dWellOiledMachine-8 S7)."""
        key = nxt["key"]
        live = self.read_live_act(key)
        if live or key in self.read_blocked_keys():
            self.write_line("refusal", act=live, key=key,
                            reason="a live act session holds the instance key" if live else "its relaunch was refused or capped")
            return None
        size = self.read_act_cap(nxt)
        if size is None:
            return None
        self.asked.add(key)
        try:   # TOOL-dWellOiledMachine-9 S5: reserved before anything is minted, so a short beat leaves nothing
            slots.remove_stale_slots(self.ledger)
            limit = slots.read_slot_limit(self.repo, self.here)
            if size > limit:   # it could never fit, so it takes no ticket that would hold the queue's head
                raise slots.SlotsShort(*slots.measure_ledger(self.ledger), limit)
            # TOOL-dWellOiledMachine-45 S6: asked in its turn, its ticket kept by the instance key across beats
            call = {"kind": "workflow" if nxt.get("script") else "agent", "item": nxt.get("item"),
                    "owner": "act:pending", "run": "act:pending",
                    "ttl": 3 * SUPERVISOR_BEAT_SECONDS, "origin": "driver", "repo": self.repo, "here": self.here,
                    "pid": os.getpid()}
            outcome, got = admission.admit(call, size, wait_s=0, ticket=self.tickets.pop(key, None))
            if outcome != "admitted":
                if outcome == "held":
                    self.tickets[key] = got
                print(inflight.render_admission_notice(self.ledger, limit), flush=True)
                raise slots.SlotsShort(*slots.measure_ledger(self.ledger), limit)
            res = got
        except slots.SlotsShort as short:
            print(f"slots — {self.slug} · short · {short.in_flight} in flight · {short.reserved} reserved · "
                  f"need {size} · limit {short.limit}", flush=True)
            return None
        except OSError as exc:   # a slot file unwritable: refused, and what it claimed ages out past its ttl
            self.write_line("refusal", key=nxt["key"], reason=f"slots · {type(exc).__name__}: {exc}"[:400])
            return None
        act_id = None
        try:
            act_id = self.run_launch_reserved(nxt, resume, kept, size, res)
        finally:
            if act_id is None:   # refused, or raised: nothing launched holds them
                slots.remove_reservation(self.ledger, res)
        return act_id

    def read_act_cap(self, nxt):
        """TOOL-dWellOiledMachine-9 S5: the act's reservation size, the most of its agents in flight at once: the
        largest stage `cap` `handoff.py stage-rows` prints for the script `nxt` names, over its `workflow` where it
        names one, a stage with no `cap` counted as one agent; 1, the headless form, where it names no script. None
        where the verb refuses or names no such workflow, journaled as a refusal."""
        script, wf = nxt.get("script"), nxt.get("workflow")
        if not script:
            return 1
        import act_binding
        try:
            rows = act_binding.read_stage_rows(str(script), self.repo, self.here)
        except act_binding.NamedCallRefused as exc:
            self.write_line("refusal", key=nxt["key"], reason=f"slots · {exc}"[:400])
            return None
        if wf and wf not in rows:
            self.write_line("refusal", key=nxt["key"], reason=f"slots · {script} serves no workflow {wf}"[:400])
            return None
        caps = [row.get("cap") for entry in ([rows[wf]] if wf else rows.values()) if isinstance(entry, dict)
                for row in (entry.get("keys") or {}).values() if isinstance(row, dict)]
        return max([c if isinstance(c, int) and not isinstance(c, bool) and c >= 1 else 1 for c in caps] or [1])

    def run_launch_reserved(self, nxt, resume, kept, size, res):
        """`run_launch`'s launch once its slots are reserved under `res` -> the act id, or None where refused."""
        key = nxt["key"]
        unit, item = nxt.get("unit") or "none", nxt.get("item") or "none"
        lease_ref = f"refs/gov/leases/{self.slug}/build"
        try:
            if self.allocate is None:
                import workspace
                ws = pathlib.Path(workspace.allocate_workspace(self.repo, self.slug, unit, lease_ref, False))
            else:
                ws = pathlib.Path(self.allocate(self.repo, self.slug, unit, lease_ref, False))
            bound = write_act_binding(self.slug, nxt, self.epoch, ws, self.here, kept=kept, resume=resume,
                                      writer=self.write_binding)
        except BindingRefused as exc:   # 79 S48: nothing launches, the caller releases `res`, a later beat retries
            self.write_line("act-launch", act=exc.act, key=key, binding=f"failed {exc.line}"[:400])
            return None
        except Exception as exc:  # noqa: BLE001 — every refusal is journaled, and the beat goes on
            self.write_line("refusal", key=key, reason=f"launch refused · {type(exc).__name__}: {exc}"[:400])
            return None
        act_id, argv, env, backend, rkey = (bound[k] for k in ("act", "argv", "env", "backend", "rkey"))
        argv = argv + ["--max-turns", str(self.turns)]
        out = act.resolve_acts_dir(ws) / f"{act_id}.out"
        _rc, head = run_git(ws, "rev-parse", "HEAD")
        proc = build_act_process(argv, env, ws, out)
        utc, image = read_utc_now(), read_pid_image(proc.pid) or pathlib.Path(proc.args[0]).name
        self.write_ledger_row(proc.pid, act_id)
        try:
            slots.set_reservation_act(self.ledger, res, act_id, proc.pid)
        except OSError as exc:   # the session runs: its slots stay reserved under `res`, owned `act:pending`
            print(f"slots — {self.slug} · {act_id} not written into {res} · {exc}", flush=True)
        self.acts[act_id] = {"key": key, "item": item, "unit": unit, "actor": nxt.get("actor"), "pid": proc.pid,
                             "proc": proc, "out": str(out), "head": head, "ws": ws, "epoch": self.epoch,
                             "rkey": rkey, "backend": backend, "script": nxt.get("script"),
                             "workflow": nxt.get("workflow"), "res": res}
        where = {k: nxt[k] for k in ("script", "workflow") if nxt.get(k)}
        self.write_line("act-launch", act=act_id, key=key, epoch=self.epoch, pid=proc.pid, image=image, utc=utc,
                        item=item, unit=unit, actor=nxt.get("actor"), head=head, workspace=ws.as_posix(),
                        out=pathlib.Path(out).as_posix(), returns=rkey, backend=backend, slots=size, res=res, **where)
        print(f"{SAY} — {self.slug} · act-launch · {act_id} · {key} · pid {proc.pid}", flush=True)
        return act_id

    def write_ledger_row(self, pid, act_id):
        """`write_proc_record`'s line: pid, token, driver pid, driver token, keepalive, utc and three argv words."""
        common_git_dir = resolve_common_dir(self.repo)  # the git dir's unattended/ sidecar, not a kit path
        path = common_git_dir / "unattended" / f"{self.slug}.procs"
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f"{pid} - {os.getpid()} - - {read_utc_now()} claude act {act_id}\n")

    def run_exits(self):
        for name, a in list(self.acts.items()):
            if self.check_live(a):
                continue
            del self.acts[name]
            if a.get("res"):   # TOOL-dWellOiledMachine-9 S6: released at the act's end
                slots.remove_reservation(self.ledger, a["res"])
            rc = a["proc"].returncode if a.get("proc") is not None else None
            result = read_last_result(a["out"]) if a.get("out") else None
            res_path = pathlib.Path(a["out"] or name).with_suffix(".result.json")
            try:
                res_path.write_text(json.dumps(result or {}), encoding="utf-8")
                rrc, _lines = act.write_act_record(name, str(res_path), self.slug, str(a["ws"]))
                record = "written" if rrc == 0 else f"exit {rrc}"
            except (OSError, ValueError, subprocess.SubprocessError, LookupError) as exc:
                record = f"refused · {exc}"[:200]
            witness = self.read_exit_witness(a)
            import act_binding   # TOOL-dWellOiledMachine-7 S7: a void reconcile is never the item's witness
            verdict, line = act_binding.run_reconcile(name, a["ws"])
            print(f"{SAY} — {self.slug} · {line}", flush=True)
            if verdict == "void":
                witness = "void"
            self.write_line("act-exit", act=name, key=a["key"], rc="gone" if rc is None else rc, witness=witness,
                            record=record, reconcile=verdict)
            self.write_headless_return(name, a, result)
            if witness == "ok" and a.get("rkey"):
                try:
                    returns.remove_returns(a["rkey"], a["ws"])
                except (OSError, ValueError) as exc:
                    print(f"{SAY} — {self.slug} · returns of {a['rkey']} not cleared · {exc}", flush=True)
            self.write_shared_rows(name, a, result)
            row = progress.record_progress(self.slug, a["key"], name, "exit",
                                           self.derive_progress_outcome(a, result, witness), self.repo)
            if row["new"] == "yes":   # S8: the lease renews on witnessed progress, never on activity
                self.run_lease_renew(row["witness"] if row["witness"] != "-" else row["unit-commit"])
            if check_relaunch_due(rc, result):
                self.pending.append(dict(a, act=name))

    def derive_progress_outcome(self, a, result, witness):
        """TOOL-dWellOiledMachine-46 S1: the ledger fields of the ended act `a`: `witness`, the newest commit since
        its launch carrying a `Gov-Transition` trailer naming this build; `unit-commit`, the workspace's tip where
        the act moved it and its exit reads `witness=ok`; `digest`, of its result's `structured_output.findings`;
        `rule`, a `refused` output's; `wait`, an open wait of the build inside its deadline."""
        out = {"witness": "-", "unit-commit": "-", "digest": "-", "rule": "-", "wait": "-"}
        if a.get("head"):
            rc, log = run_git(a["ws"], "log", "--format=%H%x1f%B%x1e", f"{a['head']}..HEAD")
            for entry in (log.split("\x1e") if not rc else []):
                sha, _sep, body = entry.strip().partition("\x1f")
                if re.search(rf"^Gov-Transition: .* build={re.escape(self.slug)}( |$)", body, re.M):
                    out["witness"] = sha
                    break
            rc, tip = run_git(a["ws"], "rev-parse", "HEAD")
            if witness == "ok" and not rc and tip != a["head"]:
                out["unit-commit"] = tip
        so = result.get("structured_output") if isinstance(result, dict) else None
        if isinstance(so, dict):
            if so.get("outcome") == "refused" and so.get("rule"):
                out["rule"] = str(so["rule"])
            if so.get("findings") is not None:
                canon = json.dumps(so["findings"], sort_keys=True, separators=(",", ":"), ensure_ascii=False)
                out["digest"] = hashlib.sha256(canon.encode("utf-8")).hexdigest()[:12]
        wait = progress.read_open_wait(self.slug, self.repo)
        out["wait"] = wait["id"] if wait else "-"
        return out

    def run_lease_renew(self, witness):
        """S8: the build lease renewed through `--lease renew` on `witness`, a commit a `new: yes` row names or an
        open wait's declaration commit; the verb decides whether the write renews -> its exit."""
        rc, out, err = run_kit_tool(self.here, "unattended", "unattended.sh",
                                    ["--lease", "renew", "build", self.slug, "--witness", witness], self.repo)
        print(f"{SAY} — {self.slug} · renew · {witness[:12]} · "
              f"{(out.strip() or err.strip() or f'exit {rc}').splitlines()[-1][:300]}", flush=True)
        return rc

    def write_wait_renewal(self):
        """S8: while an open wait of this build is inside its deadline, the lease renewed on its declaration commit
        at most once per `progress.WAIT_RENEW_SECONDS`, the build's waits read from this node's cache."""
        if time.time() - self.wait_renewed < progress.WAIT_RENEW_SECONDS:
            return None
        wait = progress.read_open_wait(self.slug, self.repo, fetch=False)
        if wait is None:
            return None
        self.wait_renewed = time.time()
        return self.run_lease_renew(wait["tip"])

    def write_headless_return(self, name, a, result):
        """S7: under the `headless` backend the process's `structured_output`, from its result, as site
        `headless`; a refused or failed write is said and the site stays re-payable."""
        value = result.get("structured_output") if isinstance(result, dict) else None
        if a.get("backend") != "headless" or not a.get("rkey") or value in (None, "", {}):
            return None
        rec = act.read_act(name, a["ws"]) or {}
        instance, _sep, task = str(rec.get("work-order") or f"{a['key']}·task-sha none").partition("·task-sha ")
        try:
            return returns.write_return(a["rkey"], {
                "key": a["rkey"], "instance": instance, "task-sha": task or "none", "site": "headless", "act": name,
                "agent": "none", "agent-type": str(a.get("actor") or "none"), "written-utc": read_utc_now(),
                "bytes": returns.measure_return_bytes(value), "outcome": "return", "return": value}, a["ws"])
        except (OSError, ValueError) as exc:
            print(f"{SAY} — {self.slug} · headless return of {name} not persisted · {exc}", flush=True)
            return None

    def read_exit_witness(self, a):
        """`missing` where a commit the act made since its launch has no commit-msg witness; `ok`; `none`."""
        if not a.get("head"):
            return "none"
        rc, out = run_git(a["ws"], "rev-list", f"{a['head']}..HEAD")
        shas = out.split() if not rc else []
        if not shas:
            return "none"
        return "ok" if all(check_commit_witnessed(a["ws"], s) for s in shas) else "missing"

    def write_shared_rows(self, name, a, result):
        """S10: each `shared_rows` entry, `{"path", "row"}`, appended under its path where that path is a shared
        record, and the paths committed alone through `enqueue_commit` with `Pass: none`."""
        rows = result.get("shared_rows") if isinstance(result, dict) else None
        if not isinstance(rows, list) or not rows:
            return None
        import commit_queue
        import workspace
        ws = pathlib.Path(a["ws"])
        try:
            conf = (ws / ".unattended.conf").read_text(encoding="utf-8")
        except OSError:
            conf = ""
        paths = []
        for r in rows:
            rel = str(r.get("path") or "") if isinstance(r, dict) else ""
            text = str(r.get("row") or "") if isinstance(r, dict) else ""
            parts = pathlib.PurePosixPath(rel).parts
            if (not rel or rel.startswith("/") or ":" in rel or ".." in parts or not text or "\n" in text
                    or not workspace.scan_shared_records([rel], conf)):
                print(f"{SAY} — {self.slug} · shared row refused · {rel[:80] or 'no path'} · not a shared record row", flush=True)
                continue
            target = ws / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            with open(target, "a", encoding="utf-8", newline="\n") as fh:
                fh.write(text + "\n")
            paths.append(rel)
        if not paths:
            return None
        message = f"records({self.slug}): the shared rows {name} returned\n\nPass: none\n"
        try:
            sha = commit_queue.enqueue_commit(self.repo, self.slug, ws, sorted(set(paths)), message, name)
        except (OSError, ValueError, LookupError, TimeoutError) as exc:
            print(f"{SAY} — {self.slug} · shared rows not committed · {exc}", flush=True)
            return None
        print(f"{SAY} — {self.slug} · shared rows committed · {sha[:12]} · {' '.join(sorted(set(paths)))}", flush=True)
        return sha

    def run_relaunch(self, a):
        """S5: relaunch `a`, an ended act needing it, as `runtime.relaunch` says, under the RESUME_ATTEMPTS cap counted
        over the instance's life by the progress ledger; past it the instance is routed to its producer."""
        key = a["key"]
        rows = progress.read_progress(self.slug, self.repo)
        if progress.check_routed(rows, key):
            self.write_line("relaunch", act=a["act"], key=key, outcome="routed")
            return None
        if progress.measure_relaunches(rows, key) >= self.attempts:
            self.write_line("relaunch", act=a["act"], key=key, outcome="cap reached", attempts=self.attempts)
            progress.route_to_producer(self.slug, key, "relaunch-cap", self.repo)
            return None
        rc, value, why = self.read_policy("runtime.relaunch")
        if rc != 0 or value not in ("fresh", "resume"):
            self.write_line("relaunch", act=a["act"], key=key, outcome="refused · runtime.relaunch",
                            reason=why if rc else f"reads {value!r}")
            return None
        resume = None
        if value == "resume":
            resume = (act.read_act(a["act"], a["ws"]) or {}).get("session")
            if not resume or resume == act.PENDING:
                self.write_line("relaunch", act=a["act"], key=key, outcome="refused · no session to resume")
                return None
        # TOOL-dWellOiledMachine-8 S7 - a fresh act is handed every return its sites persisted, so it re-pays
        # only the sites with none; a resumed session still holds its own.
        kept = returns.read_returns(a["rkey"], a["ws"]) if value == "fresh" and a.get("rkey") else None
        # TOOL-dWellOiledMachine-1001 S4: read off the dead act's named call, which an adopted act's journal line
        # does not carry; one that does not read gives none, and the relaunch runs no shell command
        import act_binding
        allow = (act_binding.read_named_call(a["act"], a["ws"]) or {}).get("allow")
        new = self.run_launch({"key": key, "item": a.get("item"), "unit": a.get("unit"), "actor": a.get("actor"),
                               "script": a.get("script"), "workflow": a.get("workflow"), "allow": allow},
                              resume=resume, kept=kept)
        if new:
            self.write_line("relaunch", act=new, prior=a["act"], key=key, outcome=LAUNCHED, value=value)
            progress.record_progress(self.slug, key, new, "relaunch", {}, self.repo)
        return new

    def run(self):
        self.write_pid_file()
        print(f"{SAY} — {self.slug} · running · epoch {self.epoch} · adopted {len(self.acts)}", flush=True)
        try:
            while True:
                rc = self.run_beat()
                if rc is not None:
                    return rc
                time.sleep(SUPERVISOR_BEAT_SECONDS)
        finally:
            if self.read_pid_owner() == os.getpid():
                self.remove_pid_file()

    def read_pid_owner(self):
        try:
            return int(resolve_pid_path(self.repo, self.slug).read_text(encoding="utf-8").split()[0])
        except (OSError, ValueError, IndexError):
            return None


# ------------------------------------------------------------------------------------------ the tick's resume
def write_resume_argv(slug, session, payload_file) -> int:
    """S11: the stalled-run resume's argv, `build_act_launch` with `resume=<session>` in the working directory's
    repository, NUL-separated on stdout. A `None` session is a held run's restart (TOOL-dWellOiledMachine-28 S6):
    the same launch with no `resume`, one fresh session. Exit 2 naming why where it is refused: a backend other
    than `headless` builds a Workflow act, not a resume."""
    kind = "resume" if session else "restart"
    try:
        text = pathlib.Path(payload_file).read_text(encoding="utf-8")
        order = {"role": "", "fan": 1, "text": text, "key": f"{kind}.{slug}", "epoch": "none"}
        argv, _env, backend, _act = act.build_act_launch(f"item.{kind}." + slug, order, HARNESS, dict(os.environ),
                                                         repo=os.getcwd(), resume=session)
    except (OSError, ValueError, launch.LaunchRefused) as exc:
        print(f"resume — refused · {exc}", file=sys.stderr)
        return 2
    if backend != "headless":
        print(f"resume — refused · runtime.spawn-backend {backend} builds a Workflow act, not a resume", file=sys.stderr)
        return 2
    sys.stdout.buffer.write(b"".join(w.encode("utf-8") + b"\0" for w in argv))
    return 0


# ------------------------------------------------------------------------------------------ the fixture
FX_SLUG, FX_KEY = "fx", "item.build.unit@TOOL-fx-1#0a1b2c3d"
FX_POSITION = {"answer": "act", "next": {"item": "item.build.unit", "unit": "TOOL-fx-1", "actor": "role:gov-builder",
                                         "key": FX_KEY}}
#: The shell commands a plant's item declares (TOOL-dWellOiledMachine-1001), and the position carrying them.
FX_ALLOW = ["Bash(git status:*)"]
FX_ALLOW_POSITION = dict(FX_POSITION, next=dict(FX_POSITION["next"], allow=FX_ALLOW))
FX_POLICY = {"runtime.admission-scope": "pool", "runtime.act-ceiling": "1.5", "run.host": "requesting-node", "runtime.relaunch": "fresh", "runtime.spawn-backend": "headless",
             "trace.identity": "session", "trace.cost": "tokens+wall", "runtime.journal": "60",
             "build.worktree": "shared"}
FX_STUB = r'''import json, os, pathlib, subprocess, sys, time
top = pathlib.Path(__file__).parent
with open(top / "stub.log", "a", encoding="utf-8") as fh:
    fh.write(json.dumps({"pid": os.getpid(), "argv": sys.argv[1:]}) + "\n")
mode = (top / "stub.mode").read_text().strip() if (top / "stub.mode").exists() else "hold"
ok = {"type": "result", "subtype": "success", "is_error": False, "duration_ms": 1000,
      "usage": {"input_tokens": 1, "output_tokens": 1}}
if mode == "hold":
    time.sleep(300)
elif mode == "exit1":
    print(json.dumps(dict(ok, subtype="error_during_execution", is_error=True)), flush=True)
    sys.exit(1)
elif mode == "commit":
    pathlib.Path("act.txt").write_text("act\n")
    subprocess.run(["git", "add", "act.txt"], capture_output=True)
    subprocess.run(["git", "-c", "user.name=act", "-c", "user.email=act@example.invalid", "commit", "-q",
                    "--no-verify", "-m", "the act's commit"], capture_output=True)
elif mode == "shared":
    ok["shared_rows"] = [{"path": "memory/DECISIONS.md", "row": "| D-fx-1 | a decision the act returned |"}]
elif mode in ("agents5", "review"):   # a Workflow act: its args' `returns` keep a site from spawning
    argv = sys.argv[1:]
    prompt = argv[argv.index("-p") + 1] if "-p" in argv else ""
    at = prompt.find(" and args ")
    args = json.JSONDecoder().raw_decode(prompt[at + len(" and args "):])[0] if at != -1 else {}
    kept = args.get("returns") or {}
    pack = (top / "stub.returns").read_text(encoding="utf-8").strip()
    if mode == "agents5":
        spawn = [(label, {"site": label}) for label in ["fx-a%d" % n for n in range(1, 6)] if label not in kept]
    else:   # 74 AC3: three lenses and a verify batch per lens, each asked through the runtime kit's returns block
        (top / "stub.args.json").write_text(json.dumps({"returns": kept}), encoding="utf-8")
        out = subprocess.run(["node", str(top / "review.js"), str(pathlib.Path(pack).parent / "returns-block.js"),
                              str(top / "stub.args.json")], capture_output=True, text=True, encoding="utf-8")
        spawn = [(s["label"], s["return"]) for s in json.loads(out.stdout or "[]")]
    with open(top / "stub.agents", "a", encoding="utf-8") as fh:
        fh.write(json.dumps([label for label, _ in spawn]) + "\n")
    if not kept:   # the first launch: its sites return and are persisted by the stop pack, then the act dies
        run_dir = pathlib.Path((top / "stub.rundir").read_text(encoding="utf-8").strip())
        run_dir.mkdir(parents=True, exist_ok=True)
        for n, (label, value) in enumerate(spawn[:2] if mode == "agents5" else spawn):
            t = run_dir / ("agent-x%d.jsonl" % n)
            t.write_text(json.dumps({"type": "assistant", "message": {"content": [
                {"type": "tool_use", "name": "StructuredOutput", "input": value}]}}) + "\n")
            (run_dir / ("agent-x%d.meta.json" % n)).write_text(json.dumps({"description": label}))
            subprocess.run([sys.executable, pack, "stop"], capture_output=True, text=True,
                           input=json.dumps({"agent_id": "x%d" % n, "agent_transcript_path": str(t)}))
        time.sleep(300)
    pathlib.Path("act5.txt").write_text("act\n")
    subprocess.run(["git", "add", "act5.txt"], capture_output=True)
    subprocess.run(["git", "-c", "user.name=act", "-c", "user.email=act@example.invalid", "commit", "-q",
                    "--no-verify", "-m", "the act's commit"], capture_output=True)
    tree = subprocess.run(["git", "rev-parse", "HEAD^{tree}"], capture_output=True, text=True).stdout.strip()
    common = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"],
                            capture_output=True, text=True).stdout.strip()
    witness = pathlib.Path(common) / "gov" / "commit-witness.log"
    witness.parent.mkdir(parents=True, exist_ok=True)
    with open(witness, "a", encoding="utf-8") as fh:
        fh.write("2026-12-13T00:00:00Z commit-msg %s\n" % tree[:8])
print(json.dumps(ok), flush=True)
'''
# TOOL-dWellOiledMachine-74 AC3 - the stub review harness the `review` mode runs: the canonical returns block, evaluated
# as a harness carries it, asks before each spawn, and each verify batch's input is the findings its lens returned.
FX_REVIEW_JS = r'''const fs = require('fs')
const B = new Function(fs.readFileSync(process.argv[2], 'utf8') +
  '\nreturn { deriveInputPrint: deriveInputPrint, renderKeptLabel: renderKeptLabel, readKeptReturn: readKeptReturn }')()
const a = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'))
const spawned = []
function run(label, prompt, answer) {
  const opts = { label: label, schema: 'fx' }
  const print = B.deriveInputPrint(prompt, opts)
  const kept = B.readKeptReturn(a, label, print)
  if (kept !== undefined) return kept
  spawned.push({ label: B.renderKeptLabel(label, print), return: answer })
  return answer
}
const finds = ['l1', 'l2', 'l3'].map((L) => run('fx · find:' + L, 'review as lens ' + L, { findings: [L + ' claim'] }))
finds.forEach((f, i) => run('fx · verify:batch-' + (i + 1), 'judge ' + JSON.stringify(f.findings), { verdicts: f.findings }))
process.stdout.write(JSON.stringify(spawned))
'''
FX_DRIVER = '''#!/usr/bin/env bash
# the fixture's driver: --claims, --lease status and --beat answered from files beside it
D=$(cd "$(dirname "$0")" && pwd)
case "$1" in
  --claims) cat "$D/claims.tsv" ;;
  --lease) cat "$D/lease.tsv" ;;
  --beat) echo "unattended: beat — $2 · renewed (fixture)" ;;
  *) echo "fixture driver: $*" >&2; exit 2 ;;
esac
'''
FX_POLICY_PY = r'''import json, pathlib, sys
vals = json.loads((pathlib.Path(__file__).parent / "policy.json").read_text())
if sys.argv[1:2] != ["get"] or len(sys.argv) < 3 or sys.argv[2] in vals.get("refuse", []) or sys.argv[2] not in vals:
    print("policy: refused · %s · the fixture's policy" % sys.argv[2:3], file=sys.stderr)
    sys.exit(2)
v = vals[sys.argv[2]]
print(json.dumps({"key": sys.argv[2], "value": v}) if "--json" in sys.argv else v)
'''
# TOOL-dWellOiledMachine-9 AC5, AC6 - the roles kit's `stage-rows` answered from a file beside it, and an item
# naming the script whose stage rows those are.
FX_HANDOFF_PY = r'''import pathlib, sys
if sys.argv[1:2] != ["stage-rows"]:
    print("handoff: refused · %s · the fixture's roles kit" % sys.argv[1:2], file=sys.stderr)
    sys.exit(2)
print((pathlib.Path(__file__).parent / "stage-rows.json").read_text())
'''
FX_SLOTS_POSITION = dict(FX_POSITION, next=dict(FX_POSITION["next"], script="fx-harness.js", workflow="fx-wf"))
FX_TABLE = ('[install]\nskill = ".claude/skills"\n\n[[capability]]\nname = "preset-session-id"\nvalue = "yes"\n'
            'measured-on = "2026-12-08"\nbinary-version = "9.9.9"\n\n'
            # TOOL-dWellOiledMachine-56 S6's launch refuses an unmeasured `bare-default`; the stub reads no login
            '[[capability]]\nname = "bare-default"\nvalue = "no"\nmeasured-on = "2026-12-08"\nbinary-version = "9.9.9"\n')


class Fixture:
    """A scratch install under the host temp directory: a bare remote, a clone holding a copy of this kit, the
    tick and its library, and stand-ins for the driver, the loop, policy and playbook kits, a stub `claude`,
    `schtasks` and `crontab` first on PATH, and a build lease of `fx` held by node `a` at epoch 4."""

    def __init__(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="sv-"))
        self.clone, self.bin = self.top / "c", self.top / "bin"
        tools = self.clone / HERE.parent.name
        self.runtime = tools / HERE.name
        names = {home: launch.resolve_kit_dir(home, anchor, HERE).name for home, anchor in
                 (("unattended", "resume-tick.sh"), ("loop", "position.py"), ("policy", "policy.py"),
                  ("playbook", "render_playbook.py"))}
        self.unattended, self.loop, self.policy = (tools / names[h] for h in ("unattended", "loop", "policy"))
        playbook = tools / names["playbook"]
        run = lambda *a, cwd=None: subprocess.run(a, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=BOUND)  # noqa: E731
        run("git", "init", "-q", "--bare", "--template=", str(self.top / "o.git"))
        run("git", "init", "-q", "--template=", str(self.clone))
        shutil.copytree(HERE, self.runtime, ignore=shutil.ignore_patterns("__pycache__", "fixtures"))
        real = launch.resolve_kit_dir("unattended", "resume-tick.sh", HERE)
        for d in (self.unattended, self.loop, self.policy, playbook, self.bin):
            d.mkdir(parents=True, exist_ok=True)
        for f in ("resume-tick.sh", "lib-unattended.sh"):
            shutil.copy2(real / f, self.unattended / f)
        files = {self.unattended / "unattended.sh": FX_DRIVER, self.loop / "position.py": "import pathlib\nprint((pathlib.Path(__file__).parent / 'position.json').read_text())\n",
                 self.policy / "policy.py": FX_POLICY_PY,
                 self.policy / "policy-shim.sh": f'#!/usr/bin/env bash\nexec "{pathlib.Path(sys.executable).as_posix()}" "$(dirname "$0")/policy.py" "$1" "$2" --json\n',
                 playbook / "render_playbook.py": "print('a')\n", self.top / "stub.py": FX_STUB,
                 self.top / "tables" / "claude-code.toml": FX_TABLE,
                 self.clone / ".unattended.conf": 'MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n',
                 self.clone / ".gitignore": "/" + HERE.parent.name + "/\n",
                 self.clone / "memory" / "DECISIONS.md": "# Decisions\n",
                 self.bin / "schtasks": f'#!/bin/sh\n[ -f "{self.top.as_posix()}/registered" ]\n',
                 self.bin / "crontab": f'#!/bin/sh\n[ -f "{self.top.as_posix()}/registered" ] && echo resume-tick\n'}
        if os.name == "nt":
            files[self.bin / "claude.cmd"] = f'@"{sys.executable}" "{self.top / "stub.py"}" %*\r\n'
        else:
            files[self.bin / "claude"] = f'#!/bin/sh\nexec "{sys.executable}" "{self.top / "stub.py"}" "$@"\n'
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))
            if path.parent == self.bin or path.suffix == ".sh":
                path.chmod(0o755)
        self.set_lease(4)
        self.set_position(FX_POSITION)
        self.set_policy()
        git = ("git", "-c", "user.name=fx", "-c", "user.email=fx@example.invalid")
        run(*git, "symbolic-ref", "HEAD", "refs/heads/main", cwd=self.clone)
        run(*git, "remote", "add", FX_REMOTE, (self.top / "o.git").as_posix(), cwd=self.clone)
        run(*git, "add", "-A", cwd=self.clone)
        run(*git, "commit", "-q", "--no-verify", "-m", "fixture", cwd=self.clone)
        run(*git, "push", "-q", FX_REMOTE, "HEAD:refs/heads/main", cwd=self.clone)
        run(*git, "fetch", "-q", FX_REMOTE, cwd=self.clone)
        run(*git, "remote", "set-head", FX_REMOTE, "main", cwd=self.clone)
        self.env = {"PATH": str(self.bin) + os.pathsep + os.environ.get("PATH", ""),
                    "GOV_HARNESS_TABLES": str(self.top / "tables"), "GOV_DEFAULT_BRANCH": "main",
                    "GOV_NODE_HOME": str(self.top / "node")}   # no plant charges this node's ledgers
        self.saved = {k: os.environ.get(k) for k in self.env}
        os.environ.update(self.env)

    def set_lease(self, epoch, fleet="a", status="live"):
        (self.unattended / "claims.tsv").write_text(f"{FX_SLUG}\t{fleet}\t{status}\t5\tLIVE\n", encoding="utf-8", newline="\n")
        (self.unattended / "lease.tsv").write_text(f"{FX_SLUG}/build\t{fleet}\t-\t{status}\tLIVE\t{epoch}\n",
                                                   encoding="utf-8", newline="\n")

    def set_position(self, pos):
        (self.loop / "position.json").write_text(json.dumps(pos), encoding="utf-8")

    def set_policy(self, **over):
        (self.policy / "policy.json").write_text(json.dumps({**FX_POLICY, **over}), encoding="utf-8")

    def set_stub(self, mode):
        (self.top / "stub.mode").write_text(mode, encoding="utf-8")

    def set_stage_cap(self, cap, fan=5):
        """A stand-in roles kit whose `stage-rows` prints workflow `fx-wf`, one stage of `cap` and `fan`."""
        roles = self.runtime.parent / launch.resolve_kit_dir("roles", "handoff.py", HERE).name
        roles.mkdir(parents=True, exist_ok=True)
        (roles / "handoff.py").write_text(FX_HANDOFF_PY, encoding="utf-8")
        rows = {"fx-wf": {"driver": "fx", "order": 1, "keys": {"build": {"role": "gov-builder", "fan": fan, "cap": cap}}}}
        (roles / "stage-rows.json").write_text(json.dumps(rows), encoding="utf-8")

    def read_slot_owners(self):
        ledger = slots.resolve_ledger(self.clone)
        return [slots.read_slot_file(d, "owner") for _k, d in slots.read_slot_dirs(ledger)]

    def read_slot_status(self):
        p = subprocess.run([sys.executable, str(self.runtime / "slots.py"), "status"], cwd=str(self.clone),
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=BOUND)
        return p.stdout

    def read_stub_log(self):
        try:
            return [json.loads(ln) for ln in (self.top / "stub.log").read_text(encoding="utf-8").splitlines() if ln]
        except OSError:
            return []

    def build_supervisor(self, epoch=4):
        sup = Supervisor(self.clone, FX_SLUG, epoch, here=self.runtime)
        sup.allocate = lambda repo, *_a: repo
        sup.bindings = []
        sup.write_binding = lambda *a: (sup.bindings.append(a), (0, "written (fixture)"))[1]
        return sup

    def run_tick(self):
        tick = self.unattended / "resume-tick.sh"
        p = subprocess.run([hosts.resolve_bash(str(tick)), str(tick), "--repo", str(self.clone)], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=600)
        return p.stdout + p.stderr

    def read_journal(self, cls):
        return read_journal_fields(self.clone, FX_SLUG, cls)

    def add_candidate(self, epoch, key, res=None):
        """A live stub session journaled `act-launch` under `epoch` with its ledger row, as a supervisor would;
        given `res`, the line carries it as the act's slot reservation."""
        exe = shutil.which("claude", path=os.environ["PATH"])
        flags = getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0) if os.name == "nt" else 0
        proc = subprocess.Popen([exe, "-p", "planted"], cwd=str(self.clone), stdin=subprocess.DEVNULL,
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=flags,
                                start_new_session=os.name != "nt")
        sup, utc = self.build_supervisor(epoch), read_utc_now()
        act_id = act.derive_act_id("a", key, utc)
        sup.write_ledger_row(proc.pid, act_id)
        sup.write_line("act-launch", act=act_id, key=key, epoch=epoch, pid=proc.pid, utc=utc,
                       image=read_pid_image(proc.pid) or pathlib.Path(exe).name, workspace=self.clone.as_posix(),
                       **({"res": res} if res else {}))
        return proc

    def read_pid_file(self):
        try:
            return int(resolve_pid_path(self.clone, FX_SLUG).read_text(encoding="utf-8").split()[0])
        except (OSError, ValueError, IndexError):
            return None

    def remove(self):
        pid = self.read_pid_file()
        if pid:
            run_tree_kill(pid)
        for row in self.read_stub_log():
            run_tree_kill(row["pid"])
        for k, v in self.saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

        def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
            os.chmod(path, 0o700)
            func(path)
        time.sleep(1)
        shutil.rmtree(self.top, onexc=remove_readonly)


def run_exit_wait(sup, bound=60):
    end = time.monotonic() + bound
    while any(sup.check_live(a) for a in sup.acts.values()) and time.monotonic() < end:
        time.sleep(0.3)


def check_alive_count(fx):
    return sum(1 for r in fx.read_stub_log() if act.check_alive(r["pid"]))


def run_stub_wait(fx, n, bound=60):
    """Until the stub log holds `n` sessions, since a planted session starts after its spawn returned."""
    end = time.monotonic() + bound
    while len(fx.read_stub_log()) < n and time.monotonic() < end:
        time.sleep(0.3)


def run_plant_start(fx):
    """AC1: two ticks; the first starts the supervisor, the second reads it live."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    one, two = fx.run_tick(), fx.run_tick()
    return [("AC1 the first tick starts the supervisor", f"{SAY} — fx · started · adopted 0 · killed 0" in one, one[-600:]),
            ("AC1 the second tick reads it live", f"{SAY} — fx · live" in two and "started" not in two, two[-600:])]


def run_plant_host_unregistered(fx):
    """AC2: run.host os-scheduler with the probe answering not registered starts nothing; requesting-node, registered, starts."""
    fx.set_position({"answer": "awaiting"})
    fx.set_policy(**{"run.host": "os-scheduler"})
    one = fx.run_tick()
    nopid = fx.read_pid_file() is None
    fx.set_policy()
    (fx.top / "registered").write_text("", encoding="utf-8")
    two = fx.run_tick()
    return [("AC2 an unregistered host starts nothing, named", "not started: run.host os-scheduler not registered" in one
             and nopid, one[-600:]),
            ("AC2 requesting-node, registered, starts", f"{SAY} — fx · started" in two, two[-600:])]


def run_plant_one_act(fx):
    """AC3: two beats over one role act launch one session, unit 1's one grant, no skip flag; an unwitnessed commit.
    1001 AC7: the position's `allow` reaches the act's named call, whose `tool` stays `none`."""
    import act_binding
    fx.set_position(FX_ALLOW_POSITION)
    fx.set_stub("hold")
    sup = fx.build_supervisor()
    sup.run_beat()
    sup.run_beat()
    log = fx.read_stub_log()
    argv = log[0]["argv"] if log else []
    launches = [f for f in fx.read_journal("act-launch") if f.get("key") == FX_KEY]
    named = (act_binding.read_named_call(launches[0].get("act"), fx.clone) if launches else None) or {}
    out = [("AC3 two beats launch exactly one session, one act-launch line", len(log) == 1 and len(launches) == 1,
            (len(log), len(launches))),
           ("1001 AC7 the act's named call holds the position's allow and tool none",
            named.get("allow") == FX_ALLOW and named.get("tool") == act_binding.NONE, named),
           ("AC3 the argv carries one --settings and no skip flag or --permission-mode",
            argv.count("--settings") == 1 and not any(b in argv for b in ("--dangerously-skip-permissions",
                                                                         "--allow-dangerously-skip-permissions",
                                                                         "--permission-mode")), argv)]
    for a in list(sup.acts.values()):
        run_tree_kill(a["pid"])
    run_exit_wait(sup)
    sup = fx.build_supervisor()   # a fresh one, so the killed act's relaunch does not race the act below
    fx.set_position(dict(FX_POSITION, next=dict(FX_POSITION["next"], key=FX_KEY + "-c")))
    fx.set_stub("commit")
    sup.run_beat()
    run_exit_wait(sup)
    fx.set_position({"answer": "awaiting"})
    sup.run_beat()
    exits = [f for f in fx.read_journal("act-exit") if f.get("key") == FX_KEY + "-c"]
    out.append(("AC3 an act's commit with no commit-msg witness exits witness=missing",
                len(exits) == 1 and exits[0].get("witness") == "missing", exits))
    return out


def run_plant_relaunch(fx, value):
    """AC4: a stub exiting 1 is relaunched as runtime.relaunch says, and the third death at RESUME_ATTEMPTS=2 is capped.
    1001 AC7: each relaunched act's named call holds the first act's `allow`."""
    import act_binding
    fx.set_position(FX_ALLOW_POSITION)
    fx.set_stub("exit1")
    fx.set_policy(**{"runtime.relaunch": value})
    sup = fx.build_supervisor()
    sup.attempts = 2
    for _ in range(4):
        sup.run_beat()
        run_exit_wait(sup)
    log = fx.read_stub_log()
    second = log[1]["argv"] if len(log) > 1 else []
    first_act = next((f.get("act") for f in fx.read_journal("act-launch")), None)
    session = (act.read_act(first_act, fx.clone) or {}).get("session") if first_act else None
    if value == "fresh":
        shape = "--resume" not in second
    else:
        shape = second[second.index("--resume") + 1:second.index("--resume") + 2] == [session] \
            and "--session-id" not in second if "--resume" in second else False
    caps = [f for f in fx.read_journal("relaunch") if f.get("outcome") == "cap reached"]
    allows = [(act_binding.read_named_call(a, fx.clone) or {}).get("allow") for a in
              [first_act] + [f.get("act") for f in fx.read_journal("relaunch") if f.get("outcome") == LAUNCHED] if a]
    return [(f"AC4 {value}: the second launch's argv", shape, second),
            (f"1001 AC7 {value}: the relaunched act's named call holds the first act's allow",
             len(allows) >= 2 and all(got == FX_ALLOW for got in allows), allows),
            (f"AC4 {value}: the third death journals cap reached and three launches stand", len(caps) >= 1 and len(log) == 3,
             (len(caps), len(log)))]


#: The stall fixture transcript every limit plant copies (TOOL-dWellOiledMachine-94 S25), and the literal reset its
#: API-error record carries, which the copy replaces.
LIMIT_TRANSCRIPT = HERE / "fixtures" / "stall" / "limit-transcript.jsonl"
LIMIT_TRANSCRIPT_RESET = "1789000000"


def read_limit_session(path=LIMIT_TRANSCRIPT) -> str:
    """The `sessionId` of the API-error record in the stall fixture transcript at `path`, or a copy of it: the
    session a limit planter binds its lease to and names as the payload's `session_id`."""
    rec = next(r for r in map(json.loads, path.read_text(encoding="utf-8").splitlines()) if r.get("isApiErrorMessage"))
    return rec["sessionId"]


def run_stall_recorder(repo, resets_at, limit="five_hour"):
    """The stall fixture transcript copied to `limit-transcript.jsonl` in `repo`'s common git dir, so no commit
    carries it, its API-error record's literal reset replaced by `resets_at` epoch seconds, its timestamp by now in
    the transcript's own form and its limit type by `limit`, and a StopFailure payload naming the copy as
    `transcript_path` and its record's session as `session_id` handed to this kit's stall recorder in `repo` -> its
    process (TOOL-dWellOiledMachine-65 S3, TOOL-dWellOiledMachine-81 S5, TOOL-dWellOiledMachine-94 S25): a fixture
    plants a limit through the recorder's one reader of the reset and its journal line, never a line or a reset
    field of its own. `repo` binds that session, `read_limit_session`, in a run-state record, or the recorder
    writes nothing. The record is dated as it is written, so the recorder reads it as this session's, fresh and in
    force (TOOL-dWellOiledMachine-91 S5); `resets_at` must lie ahead."""
    recorder = HERE / "stall-recorder.js"   # this kit's own hook since TOOL-dWellOiledMachine-28 S1
    transcript = resolve_common_dir(repo) / "limit-transcript.jsonl"
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
    lines = LIMIT_TRANSCRIPT.read_text(encoding="utf-8").splitlines()
    at = next(i for i, ln in enumerate(lines) if LIMIT_TRANSCRIPT_RESET in ln)
    lines[at] = re.sub(r'"timestamp":"[^"]*"', f'"timestamp":"{stamp}"', lines[at].replace(
        LIMIT_TRANSCRIPT_RESET, str(int(resets_at))).replace('"five_hour"', json.dumps(limit)), count=1)
    transcript.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    payload = {"session_id": read_limit_session(transcript), "cwd": str(repo), "hook_event_name": "StopFailure",
               "error": "rate_limit", "transcript_path": str(transcript)}
    return subprocess.run([shutil.which("node") or "node", str(recorder)], input=json.dumps(payload), cwd=str(repo),
                          env=dict(os.environ, GOV_PYTHON=sys.executable), capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=BOUND)


def run_plant_limit(fx):
    """AC4: a limit stall the stall recorder journals, resetting in an hour, holds the beat, its `limit-hold` line
    naming that reset (TOOL-dWellOiledMachine-65 AC2)."""
    fx.set_stub("hold")
    write_fixture_run_state(fx)
    at = int(time.time()) + 3600
    rec = run_stall_recorder(fx.clone, at)
    reset = datetime.datetime.fromtimestamp(at, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    stalls = fx.read_journal("stall")
    sup = fx.build_supervisor()
    sup.run_beat()
    holds = fx.read_journal("limit-hold")
    return [("AC4 limit: the recorder journals one stall line carrying the reset",
             [(f.get("reset"), f.get("limit_record")) for f in stalls] == [(reset, "last")],
             (stalls, rec.returncode, rec.stderr[-300:])),
            ("AC4 limit: limit-hold journaled naming the reset and nothing launched",
             len(holds) == 1 and holds[0].get("reset") == reset and not fx.read_stub_log(),
             (holds, fx.read_stub_log()))]


def write_fixture_run_state(fx):
    """The run-state record binding the stall fixture transcript's session (TOOL-dWellOiledMachine-94 S25), without
    which the stall recorder writes nothing."""
    record = fx.clone / "memory" / "builds" / FX_SLUG / "RUN.md"
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text(f"# fx - run state\n\n## Run facts\nphase: RUNNING\nsession: {read_limit_session()}\n",
                      encoding="utf-8")


def run_plant_stall_from_admission_newest(fx):
    """90 AC43: a recorder stall resetting in an hour, then the supervisor's admission stall, the slug's newest
    `stall` line: the beat holds on the recorder line. RED against a hold reading the last `stall` line of any
    reason, which reads the admission line's absent reset and launches."""
    fx.set_stub("hold")
    write_fixture_run_state(fx)
    at = int(time.time()) + 3600
    rec = run_stall_recorder(fx.clone, at)
    reset = datetime.datetime.fromtimestamp(at, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    journal.write_journal_line("stall", {"session": "s-2", "slug": FX_SLUG, "ticket": "1-fx", "waited": "999",
                                         "holders": "none", "reason": "admission"}, root=fx.clone)
    stalls = fx.read_journal("stall")
    fx.build_supervisor().run_beat()
    holds = fx.read_journal("limit-hold")
    return [("90 AC43 under a newer admission stall the beat holds on the recorder line, nothing launched",
             [f.get("reason", f.get("reset")) for f in stalls] == [reset, "admission"]
             and [f.get("reset") for f in holds] == [reset] and not fx.read_stub_log(),
             (stalls, holds, fx.read_stub_log(), rec.stderr[-300:]))]


def run_plant_reset_none_after_resume(fx):
    """90 AC43: a recorder stall reading `reset=none`, its reset already past when recorded, holds as a reset at
    `runtime.hold-ceiling` hours; the hold's hand-over past the ceiling raises the item the owner answers `resume`,
    and the resumed build's supervisor launches without holding again. RED against a `reset=none` that holds
    nothing, and against a hold that reads past the hand-over and loops on the stale line."""
    fx.set_stub("hold")
    write_fixture_run_state(fx)
    rec = run_stall_recorder(fx.clone, int(time.time()) - 3600)
    stalls = fx.read_journal("stall")
    fx.build_supervisor().run_beat()
    held, launched = fx.read_journal("limit-hold"), len(fx.read_stub_log())
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        hand_over(FX_SLUG, "none", fx.clone)
    fx.build_supervisor().run_beat()
    holds = [f for f in fx.read_journal("limit-hold") if f.get("state") != "closed"]
    return [("90 AC43 a reset=none recorder line holds at the hold ceiling, nothing launched",
             [f.get("reset") for f in stalls] == ["none"] and len(held) == 1 and held[0].get("reset", "") > read_utc_now()
             and launched == 0, (stalls, held, launched, rec.stderr[-300:])),
            ("90 AC43 after the hand-over and the owner's resume the next supervisor launches and holds no more",
             "hand-over — fx · " in said.getvalue() and len(fx.read_stub_log()) == 1 and len(holds) == 1,
             (said.getvalue()[-400:], len(fx.read_stub_log()), holds))]


def run_plant_takeover(fx):
    """AC5: the lease's epoch moves while an act runs; the next beat kills it, journals reason=fenced, exits 3."""
    fx.set_stub("hold")
    sup = fx.build_supervisor()
    sup.run_beat()
    pid = next((a["pid"] for a in sup.acts.values()), None)
    fx.set_lease(5)
    rc = sup.run_beat()
    time.sleep(1)
    killed = [f for f in fx.read_journal("act-killed") if f.get("reason") == "fenced"]
    return [("AC5 the fenced beat exits 3, kills the act's tree and journals reason=fenced",
             rc == 3 and pid is not None and not act.check_alive(pid) and check_alive_count(fx) == 0 and len(killed) == 1,
             (rc, pid, killed))]


def run_plant_kill_restart(fx):
    """AC6: the supervisor dies while its act runs; the tick adopts the act, and kills a candidate of an older epoch."""
    fx.set_stub("hold")
    (fx.top / "registered").write_text("", encoding="utf-8")
    fx.add_candidate(4, FX_KEY)   # the act a killed supervisor launched: no pid file names a live supervisor
    run_stub_wait(fx, 1)
    one = fx.run_tick()
    first = check_alive_count(fx)
    pid = fx.read_pid_file()
    if pid:   # the restarted supervisor dies too, and a candidate of an older epoch is planted beside the act
        run_tree_kill(pid)
    fx.add_candidate(3, FX_KEY + "-old")
    run_stub_wait(fx, 2)
    two = fx.run_tick()
    end = time.monotonic() + 30   # a tree kill settles after taskkill returns
    while check_alive_count(fx) > 1 and time.monotonic() < end:
        time.sleep(0.5)
    return [("AC6 the restart adopts the act: adopted 1 · killed 0, one session on the item",
             "adopted 1 · killed 0" in one and first == 1, (one[-600:], first)),
            ("AC6 a live candidate of an older epoch is killed: killed 1, one session remains",
             "killed 1" in two and check_alive_count(fx) == 1, (two[-600:], check_alive_count(fx)))]


def run_plant_adapters(fx):
    """AC7: --check-adapters names a row with no class and a reconcile row with no probe; the lander's probe
    finding the sha held records the item witnessed and runs nothing. DEPL-dShippedRelease-4 AC12: the row that serves a
    deploy item names the supervisor's build, and with no build it is refused."""
    planted = fx.top / "points.toml"
    planted.write_text(f'[[point]]\nname = "{POINT}"\npurpose = "p"\ncontract = "c"\n\n'
                       f'[[adapter]]\npoint = "{POINT}"\nname = "noclass"\ncommands = ["x.y"]\nrun = ["true"]\n\n'
                       f'[[adapter]]\npoint = "{POINT}"\nname = "noprobe"\ncommands = ["x.z"]\nclass = "reconcile"\n'
                       f'run = ["true"]\n', encoding="utf-8")
    p = subprocess.run([sys.executable, str(HERE / "supervise.py"), "--check-adapters", str(planted)],
                       capture_output=True, text=True, encoding="utf-8", timeout=BOUND)
    marker = fx.top / "landed-twice"
    (fx.runtime.parent / "push-main.sh").write_text(f'#!/bin/sh\necho ran > "{marker.as_posix()}"\n', encoding="utf-8")
    sup = fx.build_supervisor()
    got = sup.run_command({"item": "item.deploy.land", "key": "k"}, "deploy.land")
    row = next((r for r in read_adapter_rows() if "deploy.close" in r["commands"]), {"run": []})
    argv = render_adapter_argv(row["run"], row, HERE, fx.clone, sup.slug)
    try:
        bare = render_adapter_argv(row["run"], row, HERE, fx.clone)
    except LookupError as exc:
        bare = str(exc)
    return [("AC7 a row with no class and a reconcile row with no probe exit 1, naming both",
             p.returncode == 1 and "noclass · no class" in p.stdout and "noprobe · a reconcile row with no probe" in p.stdout,
             p.stdout),
            ("AC7 the lander whose probe finds the sha held is witnessed and push-main.sh is not run",
             got == ("witnessed", 0) and not marker.exists(), got),
            (f"DEPL-dShippedRelease-4 AC12 the adapter of deploy.close renders {' '.join(argv[2:])}, its build filled",
             argv[2:] == ["--deploy", "close", sup.slug] and "names a build" in bare, (argv, bare))]


def run_plant_landing(fx):
    """TOOL-aNamedLanding-1 AC8: the lander's shipped probe follows the remote ladder. The remote is not named as the
    others' is, its main declares `land`, and HEAD is land's tip, one commit past main: witnessed, no lander. HEAD past
    land's tip, or a declaration the ladder refuses, runs the lander, which gives its own reason. RED against a probe
    that spells a remote, or that reads the remote's HEAD."""
    marker = fx.top / "landed"
    # the row runs the driver's landing queue (DEPL-dShippedRelease-58 S2), so the fixture's driver is what counts the runs
    (fx.unattended / "unattended.sh").write_text(FX_DRIVER.replace(
        "  *) echo", f'  --deploy) [ "$2 $3" = "land {FX_SLUG}" ] && echo ran >> "{marker.as_posix()}" ;;\n  *) echo'),
        encoding="utf-8", newline="\n")
    run_git(fx.clone, "remote", "rename", FX_REMOTE, "ladder")
    declared = fx.clone / ".governance" / "landing-branch"
    declared.parent.mkdir(exist_ok=True)
    got = []
    for text, tip in (("land\n", "refs/remotes/ladder/land"), (None, ""), ("land\nmain\n", "refs/remotes/ladder/main")):
        if text:
            declared.write_bytes(text.encode("utf-8"))
            run_git(fx.clone, "add", "-f", ".governance/landing-branch")
            run_git(fx.clone, "commit", "-q", "--no-verify", "-m", "declare")
            run_git(fx.clone, "update-ref", "refs/remotes/ladder/main", "HEAD")
        run_git(fx.clone, "commit", "-q", "--no-verify", "--allow-empty", "-m", "work")
        if tip:
            run_git(fx.clone, "update-ref", tip, "HEAD")
        got.append((fx.build_supervisor().run_command({"item": "item.deploy.land", "key": "k"}, "deploy.land") or ("none",))[0])
        got.append(marker.exists() and len(marker.read_text(encoding="utf-8").split()))
    return [("NL1 AC8 HEAD at the declared landing branch's tip is witnessed; past it, and under a refused declaration, "
             "the lander runs", got == ["witnessed", False, "ran", 1, "ran", 2], got)]


def run_plant_shared_row(fx):
    """AC8: a decision row an act returns is committed by the supervisor alone, with Pass: none."""
    fx.set_stub("shared")
    sup = fx.build_supervisor()
    sup.run_beat()
    run_exit_wait(sup)
    fx.set_position({"answer": "awaiting"})
    sup.run_beat()
    _rc, names = run_git(fx.clone, "show", "--name-only", "--format=", "HEAD")
    _rc, body = run_git(fx.clone, "log", "-1", "--format=%B")
    return [("AC8 the supervisor's commit touches memory/DECISIONS.md alone and carries Pass: none",
             names.split() == ["memory/DECISIONS.md"] and "Pass: none" in body, (names, body))]


def read_supervisor_pids(fx):
    """Every process of this fixture's supervisors, the launcher and `supervise.py run`, by its command line."""
    if os.name == "nt":
        argv = ["powershell", "-NoProfile", "-NonInteractive", "-Command",
                f"Get-CimInstance Win32_Process -Filter \"CommandLine like '%{fx.top.name}%'\" | "
                "ForEach-Object { \"$($_.ProcessId) $($_.CommandLine)\" }"]
    else:
        argv = ["ps", "-eo", "pid=,args="]
    p = subprocess.run(argv, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=BOUND)
    rows = (ln.split(None, 1) for ln in p.stdout.splitlines())
    return [int(r[0]) for r in rows if len(r) == 2 and r[0].isdigit() and fx.top.name in r[1]
            and "supervis" in r[1] and "Win32_Process" not in r[1]]


def run_supervisor_kill(fx):
    """Kill every supervisor of the fixture and clear its pid file and claim, so the next run starts from none."""
    for pid in read_supervisor_pids(fx):
        run_tree_kill(pid)
    pidf = resolve_pid_path(fx.clone, FX_SLUG)
    pidf.unlink(missing_ok=True)
    remove_tree(pidf.with_suffix(".starting"))


def run_plant_double_tick(fx, runs=20, stale=False):
    """78 AC1: two ticks started together, twenty times over one lease with no supervisor running: one `started`
    line and one supervisor running every time, each run over a fresh node, `gov/supervisors/` removed first, and
    the tick that did not start reading the claim's rival (TOOL-dWellOiledMachine-89 AC3): `starting elsewhere`, or
    `live` where it read the pid file after the winner released. `stale` is TOOL-dWellOiledMachine-83 AC2's race: each run first
    plants a dead tick's claim older than two beats, then starts two reaping ticks and a third, the fresh claimer,
    together; a breaker that removed another breaker's fresh claim would start a second supervisor."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    tick = fx.unattended / "resume-tick.sh"
    argv = [hosts.resolve_bash(str(tick)), str(tick), "--repo", str(fx.clone)]
    log = resolve_pid_path(fx.clone, FX_SLUG).with_suffix(".log")
    claim = log.with_suffix(".starting")
    count_running = lambda: (log.read_text(encoding="utf-8", errors="replace") if log.exists() else "").count(  # noqa: E731
        f"{SAY} — fx · running")
    dead = None
    if stale:
        dead = subprocess.Popen([sys.executable, "-c", "pass"], stdin=subprocess.DEVNULL)
        dead.wait(timeout=BOUND)
    bad = []
    for n in range(runs):
        end = time.monotonic() + 30   # a killed supervisor's log handle closes after its kill returns
        while not stale and log.parent.exists() and time.monotonic() < end:
            remove_tree(log.parent)
            time.sleep(0.3)
        if not stale and log.parent.exists():
            bad.append((n, "not a fresh node", str(log.parent)))
            continue
        if dead:
            claim.mkdir(parents=True, exist_ok=True)
            (claim / "tick").write_text(f"{dead.pid} 2020-01-01T00:00:00Z\n", encoding="utf-8", newline="\n")
        before = count_running()   # the log is appended across runs, so each run counts its own lines
        pair = [subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                 text=True, encoding="utf-8", errors="replace") for _ in range(3 if stale else 2)]
        outs = [p.communicate(timeout=600)[0] for p in pair]
        started = sum(o.count(f"{SAY} — fx · started") for o in outs)
        end = time.monotonic() + 60   # a supervisor writes `running` once its own start has run
        while started and count_running() == before and time.monotonic() < end:
            time.sleep(0.3)
        time.sleep(2)   # a second supervisor, started beside the first, writes its line too
        running = count_running() - before
        rival = not stale and not all(f"{SAY} — fx · started" in o or f"{SAY} — fx · starting elsewhere" in o
                                      or f"{SAY} — fx · live" in o for o in outs)
        if started != 1 or running != 1 or rival:
            bad.append((n, started, running, [o[-300:] for o in outs]))
        run_supervisor_kill(fx)
    if stale:
        return [("83 AC2 a stale claim raced by two reapers and a fresh claimer starts exactly one supervisor, "
                 "twenty runs over", not bad, bad[:2])]
    return [("78 AC1, 89 AC3 two ticks together on a fresh node start exactly one supervisor and the other reads "
             "its rival, twenty runs over", not bad, bad[:2])]


def run_plant_recycled_pid(fx):
    """78 AC2: a pid file whose pid now belongs to another image reads `no`; the tick starts one supervisor."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    pidf = resolve_pid_path(fx.clone, FX_SLUG)
    pidf.parent.mkdir(parents=True, exist_ok=True)
    pidf.write_text(f"{os.getpid()} {read_utc_now()} recycled.exe\n", encoding="utf-8", newline="\n")
    out = fx.run_tick()
    return [("78 AC2 a recycled pid reads no and one supervisor starts",
             out.count(f"{SAY} — fx · started") == 1 and fx.read_pid_file() not in (None, os.getpid()), out[-600:])]


def run_plant_unknown_probe(fx):
    """78 AC3: the image probe fails (a `tasklist` exiting 1 first on PATH; elsewhere a pid no probe can read), so
    the tick reads `unknown`, says so and starts nothing."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    pid = os.getpid() if os.name == "nt" else "absent"
    if os.name == "nt":
        (fx.bin / "tasklist").write_bytes(b"#!/bin/sh\nexit 1\n")
    pidf = resolve_pid_path(fx.clone, FX_SLUG)
    pidf.parent.mkdir(parents=True, exist_ok=True)
    pidf.write_text(f"{pid} {read_utc_now()} python.exe\n", encoding="utf-8", newline="\n")
    out = fx.run_tick()
    held = pidf.read_text(encoding="utf-8").split()[:1] == [str(pid)]
    pidf.unlink()   # it names this process, which the fixture's removal would otherwise kill
    return [("78 AC3 an unknown read prints liveness unknown · not started and starts nothing",
             f"{SAY} — fx · liveness unknown · not started" in out and "started ·" not in out and held, out[-600:])]


def run_plant_stale_claim(fx):
    """78 AC4: a live tick's fresh claim holds the start; a dead tick's claim older than two beats is removed and
    the next tick starts one supervisor, printing its reap line with the cause `dead` (TOOL-dWellOiledMachine-94
    AC4). The claim is the factory's (S6)."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    claim = resolve_pid_path(fx.clone, FX_SLUG).with_suffix(".starting")
    write_fixture_claim(fx, claim)
    (claim / "tick").write_text(f"{os.getpid()} {read_utc_now()}\n", encoding="utf-8", newline="\n")
    one = fx.run_tick()
    dead = subprocess.Popen([sys.executable, "-c", "pass"], stdin=subprocess.DEVNULL)
    dead.wait(timeout=BOUND)
    (claim / "tick").write_text(f"{dead.pid} 2020-01-01T00:00:00Z\n", encoding="utf-8", newline="\n")
    two = fx.run_tick()
    left = [p.name for p in claim.parent.iterdir() if ".starting" in p.name]
    return [("78 AC4 a live tick's claim: the next tick prints starting elsewhere and starts nothing",
             f"{SAY} — fx · starting elsewhere" in one and "started ·" not in one, one[-600:]),
            ("78 AC4 a dead tick's stale claim is removed and one supervisor starts",
             two.count(f"{SAY} — fx · started") == 1 and not left, (two[-600:], left)),
            ("94 AC4 the dead tick's reaped claim prints its reap line naming the cause dead and an age",
             re.search(rf"{SAY} — fx · claim reaped · dead, \d+s old", two) is not None, two[-600:])]


def run_plant_msys_winpid(fx):
    """90 AC19, S19: a live tick holding its claim past two beats keeps it. The copy's beat is one second, and the
    policy shim the tick asks first under its claim waits on a release file, so the first tick holds the claim
    while a second tick runs three seconds later. The claim records the tick's pid as `check_pid_alive` reads it,
    the Windows pid under MSYS, with its image; RED against a claim recording `$$`, which `tasklist` reads dead."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    sv = fx.runtime / "supervise.py"
    sv.write_text(re.sub(r"(?m)^SUPERVISOR_BEAT_SECONDS = \d+", "SUPERVISOR_BEAT_SECONDS = 1",
                         sv.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    shim, hold, release = fx.policy / "policy-shim.sh", fx.top / "hold", fx.top / "release"
    taken = hold.with_suffix(".taken")   # the first shim call takes the hold, so no later call waits
    wait = (f'mv "{hold.as_posix()}" "{taken.as_posix()}" 2>/dev/null && {{ i=0; '
            f'while [ ! -f "{release.as_posix()}" ] && [ $i -lt 600 ]; do sleep 0.2; i=$((i+1)); done; }}\n')
    shim.write_text(shim.read_text(encoding="utf-8").replace("\n", "\n" + wait, 1), encoding="utf-8", newline="\n")
    hold.write_text("", encoding="utf-8")
    claim = resolve_pid_path(fx.clone, FX_SLUG).with_suffix(".starting")
    tick = fx.unattended / "resume-tick.sh"
    first = subprocess.Popen([hosts.resolve_bash(str(tick)), str(tick), "--repo", str(fx.clone)],
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                             text=True, encoding="utf-8", errors="replace")
    try:
        end, rec = time.monotonic() + BOUND, []
        while not (len(rec) == 3 and taken.exists()) and first.poll() is None and time.monotonic() < end:
            time.sleep(0.3)
            try:
                rec = (claim / "tick").read_text(encoding="utf-8").split(maxsplit=2)
            except OSError:
                rec = []
        rec = [s.strip() for s in rec]
        live = len(rec) == 3 and rec[0].isdigit() and read_pid_image(int(rec[0])) == rec[2]
        time.sleep(3)
        second = fx.run_tick()
    finally:
        release.write_text("", encoding="utf-8")
        out = first.communicate(timeout=600)[0]
        run_supervisor_kill(fx)   # a second supervisor, the red path's, is no pid file's
    return [("90 AC19 the claim records the tick's own pid as the probe reads it, with that image",
             live, rec),
            ("90 AC19 a live tick's claim older than two beats is kept: starting elsewhere, nothing started",
             f"{SAY} — fx · starting elsewhere" in second and "started ·" not in second, second[-600:]),
            ("90 AC19 the holding tick starts one supervisor once released", out.count(f"{SAY} — fx · started") == 1,
             out[-600:])]


def run_plant_unknown_old_claim(fx):
    """90 AC19, S50: the image probe fails (a `tasklist` exiting 1 first on PATH, and elsewhere a `uname` naming
    MSYS so it is the probe asked), so a claim's tick reads `unknown`: young it holds, older than two beats it is
    reaped and one supervisor starts. RED against a stale test reaping only on `no`: the old claim blocks."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    (fx.bin / "tasklist").write_bytes(b"#!/bin/sh\nexit 1\n")
    if os.name != "nt":
        (fx.bin / "uname").write_bytes(b"#!/bin/sh\necho MINGW64_NT-fixture\n")
    for f in ("tasklist", "uname"):
        if (fx.bin / f).exists():
            (fx.bin / f).chmod(0o755)
    claim = resolve_pid_path(fx.clone, FX_SLUG).with_suffix(".starting")
    claim.mkdir(parents=True)
    # the liveness of the plant: the probe the tick asks reads this claim's tick `unknown`, never `yes` or `no`
    probe = act.run_pid_probe("check_pid_alive", os.getpid(), "python.exe", "2020-01-01T00:00:00Z")
    (claim / "tick").write_text(f"{os.getpid()} {read_utc_now()} python.exe\n", encoding="utf-8", newline="\n")
    young = fx.run_tick()
    (claim / "tick").write_text(f"{os.getpid()} 2020-01-01T00:00:00Z python.exe\n", encoding="utf-8", newline="\n")
    old = fx.run_tick()
    left = [p.name for p in claim.parent.iterdir() if ".starting" in p.name]
    return [("90 AC19 the failing probe reads the claim's tick unknown", probe == "unknown", probe),
            ("90 AC19 a young claim whose tick reads unknown holds: starting elsewhere, nothing started",
             f"{SAY} — fx · starting elsewhere" in young and "started ·" not in young, young[-600:]),
            ("90 AC19 an unknown claim older than two beats is reaped and one supervisor starts",
             old.count(f"{SAY} — fx · started") == 1 and not left, (old[-600:], left))]


def run_plant_incomplete_claim(fx, tick, age):
    """TOOL-dWellOiledMachine-80: a claim the factory takes (TOOL-dWellOiledMachine-94 S6), whose `tick` file is
    then absent (tick None), torn or whole, its directory `age` seconds old, the tick's tick output and the claims
    left beside the pid file."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    claim = resolve_pid_path(fx.clone, FX_SLUG).with_suffix(".starting")
    write_fixture_claim(fx, claim)
    if tick is not None:
        (claim / "tick").write_text(tick, encoding="utf-8", newline="\n")
    then = time.time() - age
    os.utime(claim, (then, then))   # after the write, which moved the directory's mtime
    out = fx.run_tick()
    return out, [p.name for p in claim.parent.iterdir() if ".starting" in p.name]


def write_fixture_claim(fx, claim):
    """The start claim at `claim` taken as the tick takes it (TOOL-dWellOiledMachine-94 S6): its parent made, then
    `write_dir_lock` with a `<pid> <stamp> <image>` token, which writes `owner` and `until`, sourced from the
    fixture's own library in a bash child. The caller then writes, or omits, its `tick`. OSError where the factory
    did not take it."""
    lib = fx.unattended / "lib-unattended.sh"
    claim.parent.mkdir(parents=True, exist_ok=True)
    token = f"{os.getpid()} {read_utc_now()} {read_pid_image(os.getpid()) or pathlib.Path(sys.executable).name}"
    p = subprocess.run([hosts.resolve_bash(str(lib)), "-c", '. "$1" && write_dir_lock "$2" "$3" 0 supervisor-start',
                        "claim", lib.as_posix(), claim.as_posix(), token], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=BOUND)
    if p.returncode != 0 or not (claim / "owner").is_file():
        raise OSError(f"write_dir_lock did not take {claim}: exit {p.returncode} {(p.stdout + p.stderr)[-300:]}")


def run_plant_empty_claim(fx):
    out, left = run_plant_incomplete_claim(fx, None, 180)
    return [("80 AC1 an empty claim three minutes old is reaped as incomplete and one supervisor starts",
             f"{SAY} — fx · claim reaped · incomplete, " in out and out.count(f"{SAY} — fx · started") == 1
             and not left, (out[-600:], left))]


def run_plant_torn_claim(fx):
    dead = subprocess.Popen([sys.executable, "-c", "pass"], stdin=subprocess.DEVNULL)
    dead.wait(timeout=BOUND)
    out, left = run_plant_incomplete_claim(fx, f"{dead.pid} garbage\n", 180)
    return [("80 AC2 a claim whose stamp reads garbage, three minutes old, is reaped and one supervisor starts",
             f"{SAY} — fx · claim reaped · incomplete, " in out and out.count(f"{SAY} — fx · started") == 1
             and not left, (out[-600:], left))]


def run_plant_factory_claim_complete(fx):
    """TOOL-dWellOiledMachine-94 AC4: a claim the factory takes for a live tick, its `tick` written as
    `<pid> <stamp> <image>` as the tick writes it, three minutes old: the next tick reads it complete and live,
    keeps it and prints `starting elsewhere`. RED against a stale test reading the factory's `owner` or `until`,
    whose deadline has passed."""
    image = read_pid_image(os.getpid()) or pathlib.Path(sys.executable).name
    out, left = run_plant_incomplete_claim(fx, f"{os.getpid()} {read_utc_now()} {image}\n", 180)
    return [("94 AC4 a factory claim whose tick is live, three minutes old, is kept: starting elsewhere, nothing "
             "started", f"{SAY} — fx · starting elsewhere" in out and "started ·" not in out and "claim reaped" not in out
             and left == ["fx.starting"], (out[-600:], left))]


def run_plant_claim_is_file(fx):
    """TOOL-dWellOiledMachine-94 AC6 (S9): `gov/supervisors/` a writable directory and `<slug>.starting` a regular
    file ten seconds old, so the factory's take fails with no claim directory present: `not started · claim
    <path> not created` and never `starting elsewhere`. RED against `run_supervisors` with its absent-claim arm
    deleted, which reads every failed take as a rival."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    claim = resolve_pid_path(fx.clone, FX_SLUG).with_suffix(".starting")
    claim.parent.mkdir(parents=True, exist_ok=True)
    claim.write_text("not a claim directory\n", encoding="utf-8")
    then = time.time() - 10
    os.utime(claim, (then, then))
    out = fx.run_tick()
    said = [ln for ln in out.splitlines() if f"{SAY} — fx · not started · claim" in ln]
    return [("94 AC6 a claim path holding a file prints not started naming the claim, never starting elsewhere",
             len(said) == 1 and claim.name in said[0] and "not created" in said[0] and "starting elsewhere" not in out
             and f"{SAY} — fx · started" not in out, said or out[-600:])]


def run_plant_young_empty_claim(fx):
    out, left = run_plant_incomplete_claim(fx, None, 10)
    return [("80 AC3 an empty claim ten seconds old holds: starting elsewhere, nothing started",
             f"{SAY} — fx · starting elsewhere" in out and "started ·" not in out and "claim reaped" not in out
             and left == ["fx.starting"], (out[-600:], left))]


def run_plant_fresh_node(fx):
    """89 AC1: a git common dir holding no `gov/`; the tick makes `gov/supervisors/` and starts one supervisor."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    gov = resolve_pid_path(fx.clone, FX_SLUG).parent.parent
    remove_tree(gov)
    fresh = not gov.exists()
    out = fx.run_tick()
    return [("89 AC1 a fresh node's tick makes gov/supervisors/ and starts exactly one supervisor",
             fresh and (gov / "supervisors").is_dir() and out.count(f"{SAY} — fx · started") == 1
             and "starting elsewhere" not in out, (fresh, out[-600:]))]


def run_plant_claim_unwritable(fx):
    """89 AC2: `gov/supervisors` a regular file, so no claim can be made: `not started` naming the path, never a rival."""
    fx.set_position({"answer": "awaiting"})
    (fx.top / "registered").write_text("", encoding="utf-8")
    sups = resolve_pid_path(fx.clone, FX_SLUG).parent
    sups.parent.mkdir(parents=True, exist_ok=True)
    sups.write_text("not a directory\n", encoding="utf-8")
    out = fx.run_tick()
    said = [ln for ln in out.splitlines() if f"{SAY} — fx · not started" in ln]
    return [("89 AC2 a claim that cannot be made prints not started naming the path, never starting elsewhere",
             len(said) == 1 and "gov/supervisors" in said[0] and "starting elsewhere" not in out
             and f"{SAY} — fx · started" not in out, said or out[-600:])]


def read_args_returns(argv):
    """The `returns` of the harness args an in-session act's prompt carries, or None where it carries none."""
    prompt = argv[argv.index("-p") + 1] if "-p" in argv else ""
    at = prompt.find(" and args ")
    try:
        args = json.JSONDecoder().raw_decode(prompt[at + len(" and args "):])[0] if at != -1 else {}
    except ValueError:
        return None
    return args.get("returns") if isinstance(args, dict) else None


def run_plant_relaunch_returns(fx, mode="agents5"):
    """8 AC6: a five-agent act killed after two sites are stored is relaunched fresh with exactly those two labels
    under its harness args' `returns`, spawns exactly three agents, and its witnessed exit clears the key. Under
    `review`, 74 AC3 over the same launch: check_relaunch_changed_input."""
    fx.set_stub(mode)
    (fx.top / "review.js").write_text(FX_REVIEW_JS, encoding="utf-8")
    (fx.top / "stub.returns").write_text(str(fx.runtime / "returns.py"), encoding="utf-8")
    (fx.top / "stub.rundir").write_text(str(fx.top / "s" / "subagents" / returns.HARNESS_RUN_DIR / "wf_fx"),
                                        encoding="utf-8")
    # A recorded stand-in: the in-process launcher reads `runtime.spawn-backend` from this kit's own policy kit,
    # never the fixture's, so the Workflow act's backend is set here and restored below.
    real = launch.read_spawn_backend
    launch.read_spawn_backend = lambda cwd=None: "in-session"
    try:
        return check_relaunch_returns(fx) if mode == "agents5" else check_relaunch_changed_input(fx)
    finally:
        launch.read_spawn_backend = real


def check_relaunch_returns(fx):
    sup = fx.build_supervisor()
    sup.run_beat()
    rkey = next((a.get("rkey") for a in sup.acts.values()), None)
    end = time.monotonic() + 60
    while rkey and len(returns.read_returns(rkey, fx.clone)) < 2 and time.monotonic() < end:
        time.sleep(0.3)
    stored = sorted(returns.read_returns(rkey, fx.clone)) if rkey else []
    for a in list(sup.acts.values()):
        run_tree_kill(a["pid"])
    run_exit_wait(sup)
    sup.run_beat()   # the killed act's exit and its fresh relaunch
    run_exit_wait(sup)
    fx.set_position({"answer": "awaiting"})
    sup.run_beat()   # the relaunch's witnessed exit
    log = fx.read_stub_log()
    kept = read_args_returns(log[1]["argv"]) if len(log) > 1 else None
    try:
        spawns = [json.loads(ln) for ln in (fx.top / "stub.agents").read_text(encoding="utf-8").splitlines() if ln]
    except OSError:
        spawns = []
    exits = [f.get("witness") for f in fx.read_journal("act-exit")]
    gone = bool(rkey) and not returns.resolve_key_dir(rkey, fx.clone).exists()
    return [("8 AC6 the relaunch's harness args carry exactly the two stored labels under returns",
             stored == ["fx-a1", "fx-a2"] and isinstance(kept, dict) and sorted(kept) == stored,
             (stored, kept, [r["argv"][:3] for r in log])),
            ("8 AC6 the relaunch spawns exactly the three sites with no return",
             len(spawns) == 2 and len(spawns[0]) == 5 and spawns[1] == ["fx-a3", "fx-a4", "fx-a5"], spawns),
            ("8 AC6 after the witnessed exit the key directory is gone", gone and exits[-1:] == ["ok"], (rkey, exits))]


def check_relaunch_changed_input(fx):
    """74 AC3: a review act killed after its verify stage, one lens's kept return changed, relaunched fresh, respawns
    only the verify batch whose findings moved and reuses the other two batches and every lens."""
    sup = fx.build_supervisor()
    sup.run_beat()
    rkey = next((a.get("rkey") for a in sup.acts.values()), None)
    end = time.monotonic() + 60
    while rkey and len(returns.read_returns(rkey, fx.clone)) < 6 and time.monotonic() < end:
        time.sleep(0.3)
    stored = sorted(returns.read_returns(rkey, fx.clone)) if rkey else []
    for a in list(sup.acts.values()):
        run_tree_kill(a["pid"])
    run_exit_wait(sup)
    try:
        first = json.loads((fx.top / "stub.agents").read_text(encoding="utf-8").splitlines()[0])
    except (OSError, ValueError, IndexError):
        first = []
    lens = next((x for x in first if x.startswith("fx · find:l2 #")), None)
    if rkey and lens:   # the lens's kept return changes, as a re-run lens's findings do
        site = returns.resolve_key_dir(rkey, fx.clone) / f"{returns.derive_site_name(lens)}.json"
        doc = json.loads(site.read_text(encoding="utf-8"))
        doc["return"] = {"findings": ["l2 moved"]}
        site.write_text(json.dumps(doc), encoding="utf-8")
    sup.run_beat()   # the killed act's exit and its fresh relaunch
    run_exit_wait(sup)
    fx.set_position({"answer": "awaiting"})
    sup.run_beat()
    try:
        spawns = [json.loads(ln) for ln in (fx.top / "stub.agents").read_text(encoding="utf-8").splitlines() if ln]
    except OSError:
        spawns = []
    old = next((x for x in first if x.startswith("fx · verify:batch-2 #")), None)
    again = spawns[1] if len(spawns) > 1 else None
    return [("74 AC3 the first launch spawns three lenses and three verify batches, each stored under its input print",
             len(first) == 6 and stored == sorted(first) and all(len(x.rsplit(" #", 1)[-1]) == 8 and int(x.rsplit(" #", 1)[-1], 16) >= 0 for x in first),
             (first, stored)),
            ("74 AC3 the relaunch respawns only the verify batch whose findings moved, under a new print",
             isinstance(again, list) and len(again) == 1 and again[0].startswith("fx · verify:batch-2 #") and
             again[0] != old, spawns)]


def run_plant_void_exit(fx):
    """TOOL-dWellOiledMachine-7 AC7: a headless act, whose named call declares no spawn, whose session ran a Workflow
    starting one agent, exits `witness=void`; and the pid file carries the held epoch on its second line."""
    import act_binding
    fx.set_stub("exit0")   # no mode of the stub's: it prints its result and exits 0
    saved = os.environ.get("CLAUDE_CONFIG_DIR")
    os.environ["CLAUDE_CONFIG_DIR"] = str(fx.top / "cfg")
    try:
        sup = fx.build_supervisor()
        sup.write_pid_file()
        pid_lines = resolve_pid_path(fx.clone, FX_SLUG).read_text(encoding="utf-8").splitlines()
        resolve_pid_path(fx.clone, FX_SLUG).unlink()   # it names this process, which the fixture's removal would kill
        sup.run_beat()
        name = next(iter(sup.acts), None)
        sid = (act.read_act(name, fx.clone) or {}).get("session") if name else None
        if sid:
            act_binding.write_session_plant(fx.top / "cfg", sid, {"wf_01": ["gov-builder"]})
        run_exit_wait(sup)
        fx.set_position({"answer": "awaiting"})
        sup.run_beat()
    finally:
        if saved is None:
            os.environ.pop("CLAUDE_CONFIG_DIR", None)
        else:
            os.environ["CLAUDE_CONFIG_DIR"] = saved
    named = act_binding.read_named_call(name, fx.clone) if name else None
    exits = [f for f in fx.read_journal("act-exit") if f.get("act") == name]
    return [("7 AC7 the launch wrote the act's named call, tool none",
             isinstance(named, dict) and named.get("tool") == "none" and named.get("build") == FX_SLUG, named),
            ("7 S2 the pid file keeps <pid> <utc> <image> on line one and holds epoch 4 on line two",
             len(pid_lines) == 2 and len(pid_lines[0].split(" ")) == 3 and pid_lines[1] == "epoch 4", pid_lines),
            ("7 AC7 an agent its harness declares no spawn for exits witness=void",
             len(exits) == 1 and exits[0].get("witness") == "void" and exits[0].get("reconcile") == "void", exits)]


def run_plant_slots_short(fx):
    """9 AC5: at a limit of 2, an act whose stage declares `cap` 3 and `fan` 5 is short and launches nothing; at `cap`
    2 it launches holding 2 slots owned by the act, and its exit releases them."""
    import contextlib
    import io
    fx.set_policy(**{"runtime.agents-in-flight": 2})
    fx.set_stage_cap(3)
    fx.set_position(FX_SLOTS_POSITION)
    fx.set_stub("exit0")   # no mode of the stub's: it prints its result and exits 0
    sup = fx.build_supervisor()
    said = io.StringIO()
    with contextlib.redirect_stdout(said):
        sup.run_beat()
    short = [ln for ln in said.getvalue().splitlines() if ln.startswith("slots — ")]
    none = fx.read_stub_log()
    fx.set_stage_cap(2)
    sup.run_beat()
    name = next(iter(sup.acts), None)
    owners = fx.read_slot_owners()
    launches = [f for f in fx.read_journal("act-launch") if f.get("act") == name]
    run_exit_wait(sup)
    fx.set_position({"answer": "awaiting"})
    sup.run_beat()
    status = fx.read_slot_status()
    return [("9 AC5 cap 3 over a limit of 2 prints the short line naming need 3 and launches nothing",
             short == ["slots — fx · short · 0 in flight · 0 reserved · need 3 · limit 2"] and not none, (short, none)),
            ("9 AC5 cap 2 launches holding 2 slots owned by the act, journaled slots=2 and its res",
             bool(name) and owners == [f"act:{name}"] * 2 and len(launches) == 1 and launches[0].get("slots") == "2"
             and str(launches[0].get("res", "")).startswith("res-"), (name, owners, launches)),
            ("9 AC5 after the act's exit slots.py status prints 0 in flight",
             "slots — 0 in flight · 0 reserved · limit 2" in status, status)]


def run_plant_slots_adopt(fx):
    """9 AC6: the supervisor dies while an act of `cap` 2 runs and its slots are gone; the tick's reconcile rebuilds
    exactly 2 slots owned by the act, and the restarted supervisor adopting it adds none."""
    fx.set_policy(**{"runtime.agents-in-flight": 2})
    fx.set_stage_cap(2)
    fx.set_position(FX_SLOTS_POSITION)
    fx.set_stub("hold")
    (fx.top / "registered").write_text("", encoding="utf-8")
    sup = fx.build_supervisor()
    sup.run_beat()
    name = next(iter(sup.acts), None)
    held = fx.read_slot_owners()
    run_stub_wait(fx, 1)
    # The supervisor is killed: this one is dropped, never releasing, and its slots go as a reap past ttl takes them.
    if name:
        slots.remove_reservation(sup.ledger, sup.acts[name]["res"])
    gone = fx.read_slot_owners()
    fx.set_position({"answer": "awaiting"})
    out = fx.run_tick()
    log = resolve_pid_path(fx.clone, FX_SLUG).with_suffix(".log")
    end = time.monotonic() + 60   # the restarted supervisor's own adoption, which must add no slot
    while f"{SAY} — fx · running" not in (log.read_text(encoding="utf-8", errors="replace") if log.exists() else "") \
            and time.monotonic() < end:
        time.sleep(0.3)
    time.sleep(1)
    after = fx.read_slot_owners()
    # S7's release: the restarted supervisor dies too, and a candidate of an older epoch holding a slot is killed.
    pid = fx.read_pid_file()
    if pid:
        run_tree_kill(pid)
    old = slots.set_adopted_slots(slots.resolve_ledger(fx.clone), "act-0123456789ab", 1, os.getpid())
    fx.add_candidate(3, FX_KEY + "-old", res=old)
    run_stub_wait(fx, 2)
    two = fx.run_tick()
    released = fx.read_slot_owners()
    return [("9 AC6 the act held 2 slots, removed before the restart",
             bool(name) and held == [f"act:{name}"] * 2 and gone == [], (name, held, gone)),
            ("9 AC6 the restart adopts the act and the ledger again holds exactly 2 slots owned by it",
             "adopted 1 · killed 0" in out and after == [f"act:{name}"] * 2, (out[-600:], after)),
            ("9 S7 a killed candidate's slots are released and the adopted act's kept",
             "killed 1" in two and released == [f"act:{name}"] * 2, (two[-600:], released))]


def run_plant_binding_unreachable(fx):
    """TOOL-dWellOiledMachine-79 AC48: the binding writer answers as `bindings.sh write_binding` does with the remote
    unreachable, so nothing launches, `act-launch` names `binding=failed`, the act's slots are released, and the next
    beat, the remote back, launches. The writer is the fixture's stand-in: bindings.sh's own push is its suite's."""
    fx.set_stub("hold")
    sup = fx.build_supervisor()
    sup.write_binding = lambda *a: (2, "govref — refused · push · remote unreachable")
    sup.run_beat()
    none, owners = fx.read_stub_log(), fx.read_slot_owners()
    failed = [f for f in fx.read_journal("act-launch") if f.get("key") == FX_KEY]
    sup.write_binding = lambda *a: (0, "written (fixture)")
    sup.run_beat()
    later = fx.read_stub_log()
    for a in list(sup.acts.values()):
        run_tree_kill(a["pid"])
    run_exit_wait(sup)
    return [("79 AC48 an unreachable remote launches nothing and journals act-launch binding=failed, its slots released",
             not none and not owners and len(failed) == 1
             and str(failed[0].get("binding", "")).startswith("failed govref — refused"), (none, owners, failed)),
            ("79 AC48 a later beat, the remote back, launches the act", len(later) == 1, len(later))]


PLANTS = {"start": run_plant_start, "host-unregistered": run_plant_host_unregistered, "one-act": run_plant_one_act,
          "binding-unreachable": run_plant_binding_unreachable,
          "relaunch-fresh": lambda fx: run_plant_relaunch(fx, "fresh"),
          "relaunch-resume": lambda fx: run_plant_relaunch(fx, "resume"), "limit": run_plant_limit,
          "stall-from-admission-newest": run_plant_stall_from_admission_newest,
          "reset-none-after-resume": run_plant_reset_none_after_resume,
          "takeover": run_plant_takeover, "kill-restart": run_plant_kill_restart, "adapters": run_plant_adapters,
          "landing": run_plant_landing,
          "shared-row": run_plant_shared_row, "double-tick": run_plant_double_tick,
          "recycled-pid": run_plant_recycled_pid, "unknown-probe": run_plant_unknown_probe,
          "stale-claim": run_plant_stale_claim, "msys-winpid": run_plant_msys_winpid,
          "unknown-old-claim": run_plant_unknown_old_claim, "empty-claim": run_plant_empty_claim,
          "torn-claim": run_plant_torn_claim, "young-empty-claim": run_plant_young_empty_claim,
          "factory-claim-complete": run_plant_factory_claim_complete, "claim-is-file": run_plant_claim_is_file,
          "stale-claim-race": lambda fx: run_plant_double_tick(fx, stale=True), "fresh-node": run_plant_fresh_node,
          "claim-unwritable": run_plant_claim_unwritable, "relaunch-returns": run_plant_relaunch_returns,
          "relaunch-changed-input": lambda fx: run_plant_relaunch_returns(fx, "review"), "void-exit": run_plant_void_exit,
          "slots-short": run_plant_slots_short, "slots-adopt": run_plant_slots_adopt}


def run_fixture(plant=None) -> int:
    """Each plant over a fresh scratch install: one `supervise: ok|FAIL · <case>` line per check, exit 0 or 1."""
    bad = 0
    for name in [plant] if plant else list(PLANTS):
        fx = None
        try:
            fx = Fixture()
            results = PLANTS[name](fx)
        except Exception as exc:  # noqa: BLE001 — a fixture that raised is a failed case, named
            results = [(f"{name} ran", False, f"{type(exc).__name__}: {exc}")]
        finally:
            if fx is not None:
                fx.remove()
        for case, ok, got in results:
            bad += not ok
            print(f"supervise: {'ok' if ok else 'FAIL'} · {name} · {case}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"supervise: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant" and argv[2] in PLANTS)):
        return run_fixture(argv[2] if len(argv) == 3 else None)
    if argv[:1] == ["--check-adapters"] and len(argv) <= 2:
        return check_adapters(pathlib.Path(argv[1]) if len(argv) == 2 else HERE / "points.toml")
    if argv[:1] == ["--check-actors"] and len(argv) <= 2:
        return check_actors(pathlib.Path(argv[1]) if len(argv) == 2 else HERE / "points.toml")
    if argv[:1] == ["resume-argv"] and len(argv) == 4:
        return write_resume_argv(*argv[1:])
    if argv[:1] == ["restart-argv"] and len(argv) == 3:
        return write_resume_argv(argv[1], None, argv[2])
    if argv[:2] == ["serve", "--session"] and len(argv) == 3 and inflight.ID_RE.match(argv[2]):
        try:
            return run_serve(os.getcwd(), argv[2])
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 2
    if argv[:1] == ["run"] and len(argv) >= 4 and argv[2] == "--epoch" and argv[3].isdigit():
        rest, adopt = argv[4:], []
        while rest[:1] == ["--adopt"] and len(rest) >= 2 and act.ACT_RE.fullmatch(rest[1]):
            adopt.append(rest[1])
            rest = rest[2:]
        if not rest:
            try:
                return Supervisor(os.getcwd(), argv[1], int(argv[3]), adopt).run()
            except ValueError as exc:
                print(str(exc), file=sys.stderr)
                return 2
    print("usage: python supervise.py run <slug> --epoch <n> [--adopt <act>]... | --check-adapters [<points file>]"
          " | --check-actors [<points file>] | resume-argv <slug> <session> <payload file> | restart-argv <slug> <payload file> | serve --session <id> | --fixture [--plant <case>]",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
