#!/usr/bin/env python3
"""commit_queue.py — the build's one serial commit queue, I19 (TOOL-dWellOiledMachine-11 S6).

`enqueue_commit(repo, build, workspace, paths, message, act)` commits `paths`, and nothing else, in the
worktree `workspace` as `git commit --only -m <message> -- <paths>`, under the committer identity the act
binding's `derive_act_identity <act>` prints (TOOL-dWellOiledMachine-39), and returns the commit's sha.
Every git write a build makes through this queue takes its TURN first (`run_queued`): a ticket file per call
under `<git-common-dir>/gov/commit-queue/<build>.tickets/`, named by its arrival time, and the build's lock
`<build>.lock` beside it, held through `locks.hold_lock` (TOOL-dWellOiledMachine-12) only while the tickets
are read. A call runs when its ticket is the oldest, and its ticket stands until it returns, so two passes staging disjoint write sets reach git's
index one at a time, in arrival order, and neither meets `index.lock` (gap-conc-03).

Paths are read literally (`--literal-pathspecs`), so a pathspec's magic never stages a path the caller did
not name. The queue takes no lock and no marker of the lander's (`push-main-active` among them) and pushes
nothing: pushing is TOOL-dWellOiledMachine-40's under `build.push`. Every commit it makes carries the act's
`Gov-*` trailers, `commit_keys.derive_gov_trailers` over the act's binding, joined to `message`'s trailer block
before its attribution trailer (TOOL-dWellOiledMachine-33 S2).

WHAT IT DOES NOT CHECK: a ticket left by a process that died holds the queue until it is TICKET_STALE_S old,
after which it is dropped; a turn held longer than that by a live call is not serialised against the next.
"""
from __future__ import annotations

import os
import pathlib
import subprocess
import sys
import threading
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hosts  # noqa: E402 - the kit's one bash rule, for bindings.sh
from bindings import BINDINGS_SH, GIT_ENV_LEAKS  # noqa: E402 - the act identity's one writer and the hook leaks
import commit_keys  # noqa: E402 - the one Gov-* trailer writer
from locks import hold_lock  # noqa: E402

QUEUE_WAIT_S = 600   # seconds a call waits for its turn before it is refused
TICKET_STALE_S = 900  # a ticket older than this is a dead caller's and is dropped
GIT_BOUND = 300      # seconds one git call may take, a commit's hooks included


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
    tickets = qdir / f"{build}.tickets"
    tickets.mkdir(parents=True, exist_ok=True)
    mine = tickets / f"{time.time_ns():020d}-{os.getpid()}-{threading.get_ident()}"
    mine.write_bytes(b"")
    deadline = time.monotonic() + QUEUE_WAIT_S
    try:
        while time.monotonic() < deadline:
            waiting = []
            try:
                with hold_lock(qdir / f"{build}.lock"):   # held while the tickets are read, never through fn
                    for t in sorted(tickets.iterdir()):
                        try:
                            if t != mine and time.time() - t.stat().st_mtime > TICKET_STALE_S:
                                t.unlink()
                                continue
                        except OSError:
                            continue
                        waiting.append(t)
            except TimeoutError:
                pass
            if waiting and waiting[0] == mine:   # the oldest ticket's turn: no later ticket runs while it stands
                return fn()
            time.sleep(0.02)
        raise TimeoutError(f"commit queue — refused · {build} · no turn within {QUEUE_WAIT_S}s")
    finally:
        mine.unlink(missing_ok=True)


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
