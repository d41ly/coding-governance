#!/usr/bin/env python3
"""commit_queue.py — the build's one serial commit queue, I19 (TOOL-dWellOiledMachine-11 S6).

`enqueue_commit(repo, build, workspace, paths, message, act)` commits `paths`, and nothing else, in the
worktree `workspace` as `git commit --only -m <message> -- <paths>`, under the committer identity the act
binding's `derive_act_identity <act>` prints (TOOL-dWellOiledMachine-39), and returns the commit's sha.
Every git write a build makes through this queue takes its TURN first (`run_queued`): a ticket per call in the
one ticket queue `tickets.py` (TOOL-dWellOiledMachine-79 S28) under `<git-common-dir>/gov/commit-queue/<build>/`,
named by its arrival time, and the build's lock
`<build>.lock` beside it, held through `locks.hold_lock` (TOOL-dWellOiledMachine-12) only while the tickets
are read. A call runs when its ticket is the oldest, and its ticket stands until it returns, so two passes staging disjoint write sets reach git's
index one at a time, in arrival order, and neither meets `index.lock` (gap-conc-03).

Paths are read literally (`--literal-pathspecs`), so a pathspec's magic never stages a path the caller did
not name. The queue takes no lock and no marker of the lander's (`push-main-active` among them). Every commit it
makes carries the act's `Gov-*` trailers, `commit_keys.derive_gov_trailers` over the act's binding, joined to
`message`'s trailer block before its attribution trailer (TOOL-dWellOiledMachine-33 S2).

THE BUILD PUSH (TOOL-dWellOiledMachine-40). `write_return_commit(repo, build, workspace, act, paths, event)` is
the commit at a role return's item witness: it reads `build.push` once through the policy kit's `policy.py get`
as a process (a refusal takes the catalogue default with one `build.push — NOTE` line), commits the return's
paths through `enqueue_commit`, one commit per return, pushes where `derive_push_due(value, event)` says the
event is due, and ends with the `next —` line `next.py --tail <build>` prints. `event` is one of `PUSH_EVENTS`;
each value pushes on its own events and on `landing`, `every-item` on `pass-commit` too, a pass commit being an
item's witness; the branch pushed is the one the workspace has checked out, the build branch in `_build`. A
unit branch `gov/<build>/<unit>` is its holder's, who may hold no build lease, so it is fenced on that unit's lease
instead (TOOL-dWellOiledMachine-41 S4, -992 S1): a `fence — none` answer, no unit lease on the remote or leases
off, pushes the branch alone; the build branch stays fenced on the build lease.
`run_build_push(repo, branch, event, build=None, unit=None)` is one `git push <remote> HEAD:refs/heads/<branch>`
in `repo`, the remote the ladder `facts.resolve_remote` answers, printing `build push — <branch> <sha8> · <event>` or `build
push — not pushed: <why>`; given `build`, through its fence and the record door. It reads and writes no file of the lander's and waits on none; its bar is whatever the
pre-push hook runs on a non-default push, a declared branch bar or none. A failed push leaves the commit in
place, and the next due push carries it.

WHAT IT DOES NOT CHECK: a ticket left by a process that died holds the queue until it is TICKET_STALE_S old,
after which it is dropped; a turn held longer than that by a live call is not serialised against the next.
Who calls `write_return_commit` at each witness, and with which event, is the supervisor's act loop's
(TOOL-dWellOiledMachine-6); the `transition` and `landing` pushes are its callers' too.
"""
from __future__ import annotations

import os
import pathlib
import re
import subprocess
import sys
import threading
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hosts  # noqa: E402 - the kit's one bash rule, for bindings.sh
import launch  # noqa: E402 - the unattended driver beside this kit, for the fence read
from bindings import BINDINGS_SH, GIT_ENV_LEAKS  # noqa: E402 - the act identity's one writer and the hook leaks
import commit_keys  # noqa: E402 - the one Gov-* trailer writer
import conformance  # noqa: E402 - the one `policy.py get` reader with the catalogue default
import facts  # noqa: E402 - the remote ladder, under the remote_ladder_py parity row
from locks import hold_lock  # noqa: E402
import act as act_mod  # noqa: E402 - the act record's readiness (79 S4)
import tickets  # noqa: E402 - the one arrival-order ticket queue (79 S28)

QUEUE_WAIT_S = 600   # seconds a call waits for its turn before it is refused
TICKET_STALE_S = 900  # a ticket older than this is a dead caller's and is dropped
SWEEP_EVERY_S = 1     # seconds between two dead-pid sweeps of the queue while a call waits
GIT_BOUND = 300      # seconds one git call may take, a commit's hooks included
NEXT_BOUND = 660     # seconds `next.py --tail` may take, its engine bound and a margin
# S1's table: the events each `build.push` value pushes on besides `landing`, which every value pushes on.
PUSH_DUE = {"every-item": ("item-witness", "pass-commit"), "every-pass": ("pass-commit",),
            "every-transition": ("transition",), "at-landing": ()}
PUSH_EVENTS = ("item-witness", "pass-commit", "transition", "landing")


def run_git(cwd, *args, env=None):
    """(exit, stdout stripped, stderr stripped) of git in `cwd`, no location variable a hook exported."""
    env = {k: v for k, v in (env or os.environ).items() if k not in GIT_ENV_LEAKS}
    p = subprocess.run(["git", *args], cwd=str(cwd), stdin=subprocess.DEVNULL, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env, timeout=GIT_BOUND)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def read_common_dir(repo) -> pathlib.Path:
    rc, out, err = run_git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if rc:
        raise OSError(f"{pathlib.Path(repo).as_posix()} is no git repository: {err}")
    return pathlib.Path(out)


def run_queued(repo, build, fn):
    """`fn()` run in `build`'s turn of the queue; -> what it returns. TimeoutError past QUEUE_WAIT_S."""
    qdir = read_common_dir(repo) / "gov" / "commit-queue"
    home = qdir / build
    mine = tickets.add_ticket(home, {"pid": os.getpid(), "thread": threading.get_ident()})
    swept = time.monotonic()
    deadline = swept + QUEUE_WAIT_S
    try:
        while time.monotonic() < deadline:
            waiting = []
            try:
                with hold_lock(qdir / f"{build}.lock"):   # held while the tickets are read, never through fn
                    if time.monotonic() >= swept:   # a dead caller's ticket never blocks the head (90 S28)
                        tickets.remove_stale_tickets(home)
                        swept = time.monotonic() + SWEEP_EVERY_S   # each sweep spawns a liveness probe per ticket
                    for q in tickets.read_queue(home):
                        t = q["ticket"]
                        if t != mine and tickets.read_ticket_age(t) > TICKET_STALE_S:
                            tickets.remove_ticket(home, t)
                            continue
                        waiting.append(t)
            except TimeoutError:
                pass
            if waiting and waiting[0] == mine:   # the oldest ticket's turn: no later ticket runs while it stands
                return fn()
            time.sleep(0.02)
        raise TimeoutError(f"commit queue — refused · {build} · no turn within {QUEUE_WAIT_S}s")
    finally:
        tickets.remove_ticket(home, mine)


def read_act_identity(act) -> dict:
    """The committer variables `bindings.sh derive_act_identity <act>` prints; ValueError where it refuses."""
    sh = BINDINGS_SH.as_posix()
    p = subprocess.run([hosts.resolve_bash(sh), sh, "derive_act_identity", str(act)], stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=60)
    lines = [ln for ln in p.stdout.replace("\r", "").split("\n") if "=" in ln]
    if p.returncode or len(lines) != 2:
        raise ValueError((p.stderr.strip() or f"derive_act_identity exited {p.returncode}").splitlines()[-1])
    return dict(ln.split("=", 1) for ln in lines)


def enqueue_commit(repo, build, workspace, paths, message, act) -> str:
    """S6: `paths` committed alone in `workspace` in the build's turn, under `act`'s committer and with its
    `Gov-*` trailers; -> the sha. ValueError for no path, a refused act or an unread `trace.identity`,
    LookupError for no node salt under `salted`, OSError naming git's refusal, TimeoutError for no turn."""
    paths = [str(p) for p in paths]
    if not paths:
        raise ValueError("enqueue_commit — refused · no path to commit")
    # TOOL-dWellOiledMachine-79 S4: an act whose record still reads `session: pending` has no session to bind.
    if act_mod.read_act(act, workspace) is not None and not act_mod.check_act_ready(act, workspace):
        raise ValueError(f"commit — refused · {act} · session pending")
    env = dict(os.environ, **read_act_identity(act))
    message = commit_keys.derive_trailered_message(message, commit_keys.derive_gov_trailers(
        commit_keys.read_commit_binding(workspace, act), commit_keys.read_trace_identity(workspace), workspace))

    def run_commit():
        rc, _out, err = run_git(workspace, "--literal-pathspecs", "add", "--all", "--", *paths)
        if not rc:
            rc, _out, err = run_git(workspace, "--literal-pathspecs", "commit", "-q", "--only", "-m", message,
                                    "--", *paths, env=env)
        if rc:
            run_git(workspace, "--literal-pathspecs", "reset", "-q", "--", *paths)
            raise OSError(f"enqueue_commit — refused · git exited {rc}: {err.splitlines()[-1] if err else '-'}")
        return run_git(workspace, "rev-parse", "HEAD")[1]

    return run_queued(repo, build, run_commit)


def derive_push_due(value, event) -> bool:
    """S1: does `event` push under `build.push` `value`? ValueError for a value or an event the table lacks."""
    if value not in PUSH_DUE or event not in PUSH_EVENTS:
        raise ValueError(f"build push — refused · {value!r} · {event!r} is not a build.push value and a queue event")
    return event == "landing" or event in PUSH_DUE[value]


def read_build_fence(repo, build, unit=None):
    """TOOL-dWellOiledMachine-60 S7: the driver's `--lease fence build <build>` run once in `repo`; -> (lease ref,
    tip, beat) for a fence line, None for `fence — none` and for a project declaring no `.unattended.conf`, whose
    leases are off, or the str `lease refused · <the driver's line>` for every other answer. Given `unit`
    (TOOL-dWellOiledMachine-992 S1), `--lease fence unit <build> <unit>`, its line naming the unit lease."""
    rc, top, _err = run_git(repo, "rev-parse", "--show-toplevel")
    if rc or not (pathlib.Path(top) / ".unattended.conf").is_file():
        return None
    try:
        sh = launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"
        kind = ("unit", build, unit) if unit else ("build", build)
        p = subprocess.run([hosts.resolve_bash(sh), str(sh), "--lease", "fence", *kind], cwd=str(repo),
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=GIT_BOUND,
                           env={k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS})
    except (OSError, LookupError, subprocess.TimeoutExpired) as exc:
        return f"lease refused · the fence read did not run: {exc}"
    lines = [ln for ln in p.stdout.replace("\r", "").split("\n") if ln]
    said = lines[0] if len(lines) == 1 else f"exit {p.returncode} · {(lines or ['(empty)'])[0]}"
    m = re.fullmatch(r"fence — (\S+) ([0-9a-f]{40}(?:[0-9a-f]{24})?) ([0-9a-f]{40}(?:[0-9a-f]{24})?)", said)
    if p.returncode == 0 and said.startswith("fence — none · "):
        return None
    want = f"refs/gov/leases/{build}/" + (f"unit/{unit}" if unit else "build")
    if p.returncode == 0 and m and m[1] == want and m[2] != m[3]:
        return m[1], m[2], m[3]
    return f"lease refused · {said}"


def check_push_door(repo, ref, tip, src):
    """TOOL-dWellOiledMachine-58 S2: the memory-tree kit's `gov_record.py door <ref> <tip> <src>` run in `repo` for a
    coordination refspec pushed outside `write_gov_ref`, under GOV_DOOR_VERB `build.push`; -> None admitted, else
    the door's line, a door that does not resolve or answer `door — not wired · <why>`. Its stderr is this
    process's, so the owner's terminal reaches it."""
    try:
        door = launch.resolve_kit_dir("memory-tree", "gov_record.py", HERE) / "gov_record.py"
        p = subprocess.run([sys.executable, str(door), "door", ref, tip, src], cwd=str(repo), stdin=subprocess.DEVNULL,
                           stdout=subprocess.PIPE, text=True, encoding="utf-8", errors="replace", timeout=GIT_BOUND,
                           env=dict({k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS},
                                    GOV_DOOR_VERB="build.push"))
    except (OSError, LookupError, subprocess.TimeoutExpired) as exc:
        return f"door — not wired · {ref} · {exc}"
    if p.returncode == 0:
        return None
    return ([ln for ln in p.stdout.replace("\r", "").split("\n") if ln] or [f"door — refused · {ref} · exit {p.returncode}"])[-1]


def run_build_push(repo, branch, event, build=None, unit=None) -> tuple:
    """S3: HEAD's sha pushed to `refs/heads/<branch>` of the ladder's remote; -> (pushed, its one line, printed).
    No lander file is read or written, and nothing is waited on but the push and the hook git runs for it.
    THROUGH THE FENCE (TOOL-dWellOiledMachine-60 S7): given `build`, `read_build_fence` runs once per push; a
    fence line pushes the branch and the beat in ONE `git push --atomic` under `--force-with-lease=<lease>:<tip>`,
    so a lease taken over since the read lands nothing; `fence — none` pushes the branch alone; a refusal
    pushes nothing; given `unit` too, the fence is that unit's lease (TOOL-dWellOiledMachine-992 S1). THE RECORD
    DOOR (TOOL-dWellOiledMachine-58 S2): the beat is a coordination write outside `write_gov_ref`, so `check_push_door` judges it first, and a refusal pushes nothing."""
    rc, sha, err = run_git(repo, "rev-parse", "--verify", "-q", "HEAD")
    remote, _branch, _observed, refusal = facts.resolve_remote(repo)
    fence = read_build_fence(repo, build, unit) if build and not rc and remote else None
    door = check_push_door(repo, *fence) if fence and not isinstance(fence, str) else None
    if rc:
        why = f"no commit at HEAD: {err or '-'}"
    elif not remote:
        why = refusal or "no remote"
    elif isinstance(fence, str):
        why = fence
    elif door:
        why = door
    else:
        argv = ["push", "-q", remote, f"HEAD:refs/heads/{branch}"]
        if fence:
            lease, tip, beat = fence
            argv = ["push", "-q", "--atomic", f"--force-with-lease={lease}:{tip}", remote, f"HEAD:refs/heads/{branch}",
                    f"{beat}:{lease}"]
        try:
            rc, _out, err = run_git(repo, *argv)
        except subprocess.TimeoutExpired:
            rc, err = 1, f"error: no exit within {GIT_BOUND}s, its hook's bar included"
        said = err.splitlines() or ["-"]
        said = next((ln for ln in said if ln.startswith(("fatal:", "error:"))), said[-1])
        said = re.sub(r"://[^/@\s]+@", "://", said)   # a URL's user part, a credential among them, is never printed
        why = f"git push exited {rc}: {said}" if rc else ""
    line = f"build push — not pushed: {why}" if why else f"build push — {branch} {sha[:8]} · {event}"
    print(line)
    return not why, line


def write_return_commit(repo, build, workspace, act, paths, event) -> str:
    """S2: a role return's `paths` committed in the build's turn at its item witness, pushed where `build.push`
    makes `event` due, then the `next —` line printed; -> the commit's sha. Refuses as `enqueue_commit` does,
    and with ValueError for an event the table lacks, before anything is committed."""
    value = conformance.read_key_value("build.push", "build.push", cwd=str(workspace))
    due = derive_push_due(value, event)
    unit = commit_keys.read_commit_binding(workspace, act).get("unit")
    # A return at its pass commit is that unit's pass; every other return names it and is none.
    trailer = f"\n\nPass: {unit if event == 'pass-commit' else 'none'}" if unit else ""
    sha = enqueue_commit(repo, build, workspace, paths, f"{unit or build}: the return of {act} · {event}{trailer}",
                         act)
    if due:
        rc, branch, _err = run_git(workspace, "symbolic-ref", "-q", "--short", "HEAD")
        if rc:
            print(f"build push — not pushed: {pathlib.Path(workspace).as_posix()} is on no branch")
        else:
            leaf = branch[len(f"gov/{build}/"):] if branch.startswith(f"gov/{build}/") else ""
            # A unit branch is its holder's, who may hold no build lease, so it is fenced on its unit lease instead
            # (TOOL-dWellOiledMachine-41 S4, -992 S1); the build branch `_build` stays fenced on the build lease.
            run_build_push(workspace, branch, event, build, None if leaf in ("", "_build") else leaf)
    try:
        p = subprocess.run([sys.executable, str(HERE / "next.py"), "--tail", build], cwd=str(workspace),
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=NEXT_BOUND)
        tail = (p.stdout.strip().splitlines() or [f"next — none · unread · next.py --tail exited {p.returncode}"])[-1]
    except (OSError, subprocess.TimeoutExpired) as exc:
        tail = f"next — none · unread · next.py --tail did not finish: {exc}"
    print(tail)
    return sha


# ---- the fixture (TOOL-dWellOiledMachine-79 S4, S28): one scratch repository per plant ---------------------------
PLANTS = ("pending-act", "ordering", "dead-head-ticket")


def run_plant_pending_act(top):
    """S4: an act whose record reads `session: pending` is refused `session pending`, and nothing is committed."""
    run_git(top, "init", "-q")
    run_git(top, "commit", "-q", "--no-verify", "--allow-empty", "-m", "base")
    head = run_git(top, "rev-parse", "HEAD")[1]
    a = "act-0a1b2c3d4e5f"
    act_mod.write_act_pending({"act": a, "item": "item.fx.unit", "work-order": "-", "harness": "claude-code",
                               "session": act_mod.PENDING, "node": "a", "cause": "none", "epoch": "1",
                               "transcript": "claude-code:-", "state": "launching"}, top)
    (top / "ret.txt").write_text("a return\n", encoding="utf-8")
    try:
        enqueue_commit(top, "fx", top, ["ret.txt"], "a return", a)
        said = "enqueued"
    except (OSError, ValueError, LookupError, TimeoutError) as exc:
        said = str(exc)
    print(said)
    return "session pending" in said and run_git(top, "rev-parse", "HEAD")[1] == head


def run_plant_ordering(top):
    """S28: calls entering the queue while the head holds its turn run in arrival order, one at a time."""
    run_git(top, "init", "-q")
    ran, threads, lock = [], [], threading.Lock()

    def run_ticket(n):
        def add_arrival():
            with lock:
                ran.append(n)
            time.sleep(0.2 if n == 0 else 0.01)
        run_queued(top, "fx", add_arrival)

    for n in range(5):
        th = threading.Thread(target=run_ticket, args=(n,))
        th.start()
        threads.append(th)
        time.sleep(0.05)   # each ticket is added after the one before it
    for th in threads:
        th.join(60)
    print(f"ran in order {ran}")
    return ran == list(range(5))


def run_plant_dead_head_ticket(top):
    """90 S28: a head ticket whose caller's pid has exited is swept, so the next call runs at once."""
    run_git(top, "init", "-q")
    home = read_common_dir(top) / "gov" / "commit-queue" / "fx"
    p = subprocess.run([sys.executable, "-c", "import os; print(os.getpid())"], capture_output=True, text=True,
                       encoding="utf-8")
    tickets.add_ticket(home, {"pid": int(p.stdout.strip())})   # a pid that has exited
    start = time.monotonic()
    got = run_queued(top, "fx", lambda: "ran")
    took = time.monotonic() - start
    print(f"{got} after {took:.1f}s, {len(tickets.read_queue(home))} ticket(s) left")
    return got == "ran" and took < 30 and not tickets.read_queue(home)


def run_fixture(plant=None) -> int:
    import tempfile
    failed = 0
    for name in [plant] if plant else PLANTS:
        with tempfile.TemporaryDirectory(prefix="cq-fx-") as d:
            ok = {"pending-act": run_plant_pending_act, "ordering": run_plant_ordering,
                  "dead-head-ticket": run_plant_dead_head_ticket}[name](pathlib.Path(d))
        print(f"{'ok' if ok else 'FAIL'}  {name}")
        failed += not ok
    print(f"commit queue fixture — {len(PLANTS) if plant is None else 1} case(s), {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    args = sys.argv[1:]
    if args[:1] == ["--fixture"] and (len(args) == 1 or (len(args) == 3 and args[1] == "--plant" and args[2] in PLANTS)):
        sys.exit(run_fixture(args[2] if len(args) == 3 else None))
    print(f"usage: python commit_queue.py --fixture [--plant {'|'.join(PLANTS)}]", file=sys.stderr)
    sys.exit(2)
