# **Serves:** journal TOOL-aTetheredBrood-5
# **Caused-by:** TOOL-aTetheredBrood-5
"""Instrument: what git does with a push whose hook is ended by TerminateProcess, and in which order.

    python <this file> [hook-first] [git-first] [sweep]        every case when none is named

Each case is a fixture repository with a bare remote beside it and a registry of its own, under a short
folder of the temp root. Its hook traps TERM, HUP and INT, writes its Windows pid and waits on a sleep.
`hook-first` ends the hook while its git lives; `git-first` ends every git of the fixture and then the
hook; `sweep` ends a fixture lander, which registered itself through the canonical block, and lets the
kit's own `sweep` end what it left. Every process is a member of a kill-on-close job of this program's,
holds no live owner key, and is ended through a handle opened on a member of that job.

Exit 0: every case that ran read as the spec's section 4 says. Windows only, and says so elsewhere.
"""
import ctypes
import os
import shutil
import subprocess
import sys
import tempfile
import time

GRACE_S, BOUND_S = 3, 12
CONF = ('PROCMON_OWNER_MODE="%s"\nPROCMON_OWNER_BOUND_S="%d"\nPROCMON_OWNER_TICK_S="1"\n'
        'PROCMON_OWNER_GRACE_S="%d"\n')
HOOK = '#!/usr/bin/env bash\ntrap "" TERM HUP INT\ncat "/proc/$$/winpid" > ../hook.tmp\nmv ../hook.tmp ../hook.pid\nsleep 300\nexit 1\n'
LANDER = ('. "$BLOCK"\nwrite_launcher_owner push-main "$PY" "$TETHER"\nprintf "%s\\n" "${PROCMON_OWNERS:-}" > ../owners\n'
          'cat "/proc/$$/winpid" > ../lander.pid\ngit push -q origin main\n')

ROOT = os.path.dirname(os.path.abspath(__file__))
while not os.path.exists(os.path.join(ROOT, ".git")):
    ROOT = os.path.dirname(ROOT)
KIT = os.path.join(ROOT, "tools", "process-monitor")
sys.path.insert(0, KIT)
import owner  # noqa: E402
import tether  # noqa: E402


def build_job():
    """A job whose members end when its last handle closes."""
    job = owner.K32.CreateJobObjectW(None, None)
    limit = (ctypes.c_ubyte * 144)()
    ctypes.cast(ctypes.byref(limit, 16), ctypes.POINTER(ctypes.c_ulong))[0] = 0x2000
    owner.K32.SetInformationJobObject(job, 9, limit, 144)
    return job


def read_members(job):
    class Members(ctypes.Structure):
        _fields_ = [("n", ctypes.c_ulong), ("c", ctypes.c_ulong), ("p", ctypes.c_size_t * 1024)]
    box, query = Members(), owner.K32.QueryInformationJobObject
    query.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_ulong, ctypes.c_void_p]
    if not query(job, 3, ctypes.byref(box), ctypes.sizeof(box), None):
        raise ctypes.WinError(ctypes.get_last_error())
    return {int(box.p[i]) for i in range(box.c)}


def build_env(**more):
    kept = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "GIT_", "GOV_", "PROCMON_"))}
    return dict(kept, **more)


def run_gated(job, argv, cwd, env, **keys):
    """A python that runs `argv` only once it is a member of `job`, and exits as it does."""
    body = ("import subprocess, sys; sys.stdin.readline()\n"
            "sys.exit(subprocess.call(sys.argv[1:], stdin=subprocess.DEVNULL))")
    proc = subprocess.Popen([sys.executable, "-c", body, *argv], cwd=cwd, env=env, stdin=subprocess.PIPE, **keys)
    if not owner.K32.AssignProcessToJobObject(job, int(proc._handle)):
        proc.kill()
        raise OSError("the fixture could not be put in its job")
    proc.stdin.write(b"go\n")
    proc.stdin.flush()
    return proc


def run_git(cwd, *argv):
    return subprocess.run(["git", *argv], cwd=cwd, env=build_env(), capture_output=True, timeout=60, text=True)


def write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def build_fixture(base, mode):
    """A work tree with one commit, its waiting hook, its conf and its bare remote."""
    work, hooks = os.path.join(base, "w"), os.path.join(base, "h")
    os.makedirs(hooks)
    write_text(os.path.join(hooks, "pre-push"), HOOK)
    run_git(base, "init", "-q", "--bare", "-b", "main", "r.git")
    run_git(base, "init", "-q", "-b", "main", "w")
    for key, value in (("user.name", "t"), ("user.email", "t@e"), ("core.hooksPath", hooks),
                       ("remote.origin.url", os.path.join(base, "r.git"))):
        run_git(work, "config", key, value)
    write_text(os.path.join(work, ".process-monitor.conf"), CONF % (mode, BOUND_S, GRACE_S))
    run_git(work, "commit", "-q", "--allow-empty", "-m", "c")
    return work


def check_until(test, bound_s):
    limit = time.monotonic() + bound_s
    while not test():
        if time.monotonic() >= limit:
            return False
        time.sleep(0.1)
    return True


def read_pid(path):
    if not check_until(lambda: os.path.exists(path) and os.path.getsize(path), 30):
        raise RuntimeError("%s was not written" % path)
    with open(path, encoding="utf-8") as fh:
        return int(fh.read())


def run_one_end(job, pid, code=9):
    """End `pid`, a member of `job`, through one handle."""
    handle = owner.K32.OpenProcess(0x1 | owner.QUERY_LIMITED | 0x100000, False, pid)
    if not handle or pid not in read_members(job):
        raise RuntimeError("%d is no live member of the fixture's job" % pid)
    owner.K32.TerminateProcess(handle, code)
    owner.K32.WaitForSingleObject(handle, 5000)
    owner.K32.CloseHandle(handle)


def read_images(job):
    """`(start, winpid, image)` of every member but console hosts, oldest first."""
    mine = read_members(job)
    return sorted((r["start"], r["winpid"], r["image"]) for r in owner.read_process_table()
                  if r["winpid"] in mine and r["start"] and r["image"].lower() != owner.CONSOLE_HOST)


def read_landed(work):
    got = run_git(os.path.join(os.path.dirname(work), "r.git"), "rev-parse", "-q", "--verify", "main")
    return got.stdout.strip()


def run_order(base, job, first):
    work = build_fixture(base, "off")
    push = run_gated(job, ["git", "push", "-q", "origin", "main"], work, build_env())
    hook = read_pid(os.path.join(base, "hook.pid"))
    if first == "git":
        for _start, pid, image in read_images(job):
            if tether.check_git_image(image) and pid in read_members(job):
                run_one_end(job, pid)
    run_one_end(job, hook)
    code = push.wait(60)
    landed = read_landed(work)
    print("%s-first: git's exit %d · the remote's main %s" % (first, code, landed or "absent"))
    return (code == 0 and landed != "") if first == "hook" else (code != 0 and landed == "")


def run_sweep(base, job):
    """The lander registers under `off`, so its own watcher leaves and the sweep alone ends what is left."""
    work = build_fixture(base, "off")
    script = os.path.join(base, "lander.sh")
    write_text(script, LANDER)
    tool = os.path.join(KIT, "tether.py")
    run_gated(job, [owner.resolve_shell()[0], script], work, build_env(
        BLOCK=os.path.join(ROOT, "tools", "lib", "launcher-owner.sh").replace("\\", "/"),
        PY=sys.executable.replace("\\", "/"), TETHER=tool.replace("\\", "/")))
    hook, lander = read_pid(os.path.join(base, "hook.pid")), read_pid(os.path.join(base, "lander.pid"))
    with open(os.path.join(base, "owners"), encoding="utf-8") as fh:
        chain = fh.read().strip()
    beats = os.path.join(work, ".git", "procmon", "watch")
    left = check_until(lambda: any((tether.read_record(os.path.join(beats, n)) or {}).get("exiting")
                                   for n in os.listdir(beats) if n.endswith(".json")), 30)
    time.sleep(1)
    print("sweep: chain %s · lander %d · hook %d · the watcher left under off: %s" % (chain, lander, hook, left))
    write_text(os.path.join(work, ".process-monitor.conf"), CONF % ("reap", BOUND_S, GRACE_S))
    run_one_end(job, lander)
    time.sleep(0.5)
    print("sweep: after the lander's end: %s" % " ".join(i for _s, _p, i in read_images(job)))
    began, other = time.monotonic(), build_job()
    done = run_gated(other, [sys.executable, tool, "sweep", "--root", work], work, build_env(),
                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    said = done.communicate(timeout=90)[0].decode("utf-8", "replace")
    empty = check_until(lambda: not read_members(job), max(0.1, BOUND_S - (time.monotonic() - began)))
    took, landed = time.monotonic() - began, read_landed(work)
    print(said.strip())
    with open(os.path.join(work, ".git", "procmon", "sweeps.log"), encoding="utf-8") as fh:
        print("sweep: ended %s" % " ".join(":".join(line.split("\t")[4:]).strip() for line in fh))
    # A process that was ending by itself when its end was sent reads `denied`, and the sweep exits 1 over it.
    print("sweep: exit %d · members left %s after %.1f s of a bound of %d · the remote's main %s" % (
        done.returncode, [i for _s, _p, i in read_images(job)], took, BOUND_S, landed or "absent"))
    return empty and not landed and chain.startswith("push-main:%d:" % lander)


def main(argv):
    if os.name != "nt":
        print("hookkill: not exercised on POSIX, where a signal death of a hook reads as a failure to git")
        return 0
    cases = {"hook-first": lambda b, j: run_order(b, j, "hook"),
             "git-first": lambda b, j: run_order(b, j, "git"), "sweep": run_sweep}
    bad = 0
    for name in argv or list(cases):
        base, job = tempfile.mkdtemp(prefix="hk"), build_job()
        try:
            held = cases[name](base, job)
        finally:
            owner.K32.CloseHandle(job)
            time.sleep(0.5)
            shutil.rmtree(base, onexc=lambda f, p, _e: (os.chmod(p, 0o700), f(p)))
        print("hookkill: %s %s" % (name, "holds" if held else "DOES NOT HOLD"))
        bad |= not held
    return int(bad)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
