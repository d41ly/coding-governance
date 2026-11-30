# **Serves:** journal TOOL-aTetheredBrood-7
# **Caused-by:** TOOL-aTetheredBrood-7
"""adoption.py — T8: the process-monitor kit installed in a fixture repository, checked, then taken out
by the kit README's steps, and nothing of it left (TOOL-aTetheredBrood-7 S7, AC5, AC7).

    python <this file> [--skip-step <n>]...   # the install, the check and the five take-out steps
    python <this file> --fragments            # every hook fragment of this repository against its settings

EXIT 0 every assertion held · 1 one failed, named · 2 it could not measure, named.

`--skip-step <n>` leaves out step n of the README's "Taking it out", 1 to 5, which is the staged break:
each step's absence is a failed assertion. Every process this starts is in one kill-on-close job that
this process holds, so nothing outlives it, and the job is what "no process of the fixture is alive"
reads. The fixture's registry is its own; the environment of every child carries no owner name.
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time
import uuid

REPO = pathlib.Path(__file__).resolve().parents[4]
KIT = REPO / "tools" / "process-monitor"
sys.path.insert(0, str(KIT))
import leak_shapes as L  # noqa: E402  the catalogue's oracle and its environment scrub, not copied
import tether  # noqa: E402

FRAGMENTS = ("procmon-hook.fragment.json", "procmon-session.fragment.json")
CALL_BOUND_S = 120
READY_BOUND_S = 60


class NotMeasured(Exception):
    """The run could not measure what it was asked to."""


def run_quiet(argv, cwd, payload=None):
    """`(exit, last line)` of one bounded call, its output never printed whole."""
    try:
        done = subprocess.run(argv, cwd=cwd, input=payload, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=CALL_BOUND_S, stdin=None if payload else subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        raise NotMeasured("%s did not answer within %d s" % (os.path.basename(argv[1]), CALL_BOUND_S))
    lines = (done.stdout + done.stderr).strip().splitlines()
    return done.returncode, lines[-1] if lines else ""


def check_fragments():
    """AC7: `settings-merge.py --check` is 0 for every tracked fragment of the two kits."""
    rels = subprocess.run(["git", "ls-files", "--", "tools/process-monitor/*.fragment.json",
                           "tools/hooks/*.fragment.json"], cwd=REPO, capture_output=True, text=True,
                          encoding="utf-8").stdout.split()
    bad = 0
    for rel in rels:
        code, last = run_quiet([sys.executable, "tools/settings-merge.py", "--check", "--fragment", rel], REPO)
        bad += code != 0
        print("fragment %s\texit %d%s" % (rel, code, "" if code == 0 else ": " + last))
    print("adoption --fragments: %d fragment(s) graded, %d in drift" % (len(rels), bad))
    if not rels:
        print("adoption --fragments: no fragment was found, so nothing was graded")
        return 2
    return 1 if bad else 0


def build_fixture(top):
    """A repository holding the kit, the settings merger and a conf from the template: its root."""
    root = os.path.join(top, "repo")
    subprocess.run(["git", "init", "-q", root], check=True, stdin=subprocess.DEVNULL)
    shutil.copytree(KIT, os.path.join(root, "tools", "process-monitor"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(REPO / "tools" / "settings-merge.py", os.path.join(root, "tools"))
    text = (KIT / "process-monitor.template.conf").read_text(encoding="utf-8")
    text = re.sub(r'(?m)^PROCMON_ROOTS=.*$', lambda _m: 'PROCMON_ROOTS="%s"' % root.replace("\\", "/"), text)
    pathlib.Path(root, ".process-monitor.conf").write_text(text, encoding="utf-8", newline="\n")
    return root


def set_mode(root, value):
    path = pathlib.Path(root, ".process-monitor.conf")
    text = re.sub(r'(?m)^PROCMON_OWNER_MODE=.*$', 'PROCMON_OWNER_MODE="%s"' % value,
                  path.read_text(encoding="utf-8"))
    path.write_text(text, encoding="utf-8", newline="\n")


def read_watcher(home):
    """The pid of the first watcher whose heartbeat appears, waited for."""
    limit = time.monotonic() + READY_BOUND_S
    while time.monotonic() < limit:
        folder = os.path.join(home, "watch")
        for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else ():
            beat = tether.read_record(os.path.join(folder, name)) or {}
            if isinstance(beat.get("pid"), int):
                return beat["pid"]
        time.sleep(0.5)
    raise NotMeasured("no watcher wrote a heartbeat within %d s" % READY_BOUND_S)


def run_adoption(skips):
    job = L.JobOracle()
    job.add(os.getpid())
    me = os.getpid()
    top = tempfile.mkdtemp(prefix="u7ad")
    root = build_fixture(top)
    py, bash, node = sys.executable, L.resolve_bash(), L.resolve_program("node")
    common = os.path.realpath(os.path.join(root, ".git"))
    home, stamp = os.path.join(common, "procmon"), os.path.join(common, "procmon-stamp")
    held = os.path.join(top, "fragments")
    os.makedirs(held)
    fails = []
    for frag in FRAGMENTS:
        shutil.copy(os.path.join(root, "tools", "process-monitor", frag), held)
        code, last = run_quiet([py, "tools/settings-merge.py", "--fragment", "tools/process-monitor/" + frag], root)
        if code:
            raise NotMeasured("the merger did not wire %s: %s" % (frag, last))
    code, last = run_quiet([bash, "tools/process-monitor/adopt-process-monitor.sh", "--check"], root)
    print("install\tadopt-process-monitor.sh --check exit %d: %s" % (code, last))
    if code:
        fails.append("the clean install's check exited %d" % code)
    owner = subprocess.Popen([py, "-c", "import time;time.sleep(600)"], stdin=subprocess.DEVNULL)
    code, last = run_quiet([py, os.path.join(root, "tools", "process-monitor", "tether.py"), "register", "--session", uuid.uuid4().hex, "--pid",
                            str(owner.pid), "--watch", "--root", root], root)
    if code:
        raise NotMeasured("the fixture session did not register: %s" % last)
    watcher = read_watcher(home)
    run_quiet([node, os.path.join(root, "tools", "process-monitor", "procmon-hook.js")], root,
              payload=json.dumps({"hook_event_name": "PostToolUse", "tool_name": "Bash", "cwd": root}))
    if not os.path.exists(stamp):
        raise NotMeasured("the hook wrote no throttle stamp, so step 5 would remove nothing")
    print("install\tone watcher, one stamp and one registry stand before the take-out")
    tick = tether.read_owner_conf(root)["tick"]
    steps = {
        1: lambda: set_mode(root, "off"),
        2: lambda: check_gone(job, watcher, 3 * tick),
        3: lambda: [run_quiet([py, "tools/settings-merge.py", "--unwire", "--fragment",
                               "tools/process-monitor/" + frag], root) for frag in FRAGMENTS],
        4: lambda: (L.remove_tree(os.path.join(root, "tools", "process-monitor")),
                    os.remove(os.path.join(root, ".process-monitor.conf"))),
        5: lambda: (os.remove(stamp), L.remove_tree(home)),
    }
    for n, act in steps.items():
        if n in skips:
            print("step %d\tskipped" % n)
            continue
        try:
            act()
            print("step %d\tdone" % n)
        except OSError as exc:
            print("step %d\tfailed: %s" % (n, exc.strerror or exc))
    owner.kill()
    owner.wait(CALL_BOUND_S)
    for frag in FRAGMENTS:
        code, _last = run_quiet([py, "tools/settings-merge.py", "--check", "--fragment",
                                 os.path.join(held, frag)], root)
        print("check\tsettings-merge --check --fragment %s exit %d" % (frag, code))
        if code != 1:
            fails.append("%s is still wired: --check exited %d" % (frag, code))
    settings = pathlib.Path(root, ".claude", "settings.json")
    if settings.exists() and "procmon-hook.js" in settings.read_text(encoding="utf-8"):
        fails.append("a settings command still names procmon-hook.js")
    for what, path in (("the kit's directory", os.path.join(root, "tools", "process-monitor")),
                       ("the conf", os.path.join(root, ".process-monitor.conf")),
                       ("the throttle stamp", stamp), ("the registry directory", home)):
        if os.path.lexists(path):
            fails.append("%s is left" % what)
    time.sleep(1)
    alive = {pid: got for pid, got in job.read_members().items() if pid != me}
    print("check\t%d process(es) of the fixture's job alive" % len(alive))
    if alive:
        fails.append("%d process(es) of the fixture are alive: %s" % (
            len(alive), ", ".join("%d %s" % (p, g[1]) for p, g in sorted(alive.items()))))
    for line in fails:
        print("RED: " + line)
    print("adoption: %s · %d step(s) skipped · %d failed assertion(s)" % ("RED" if fails else "ok", len(skips),
                                                                       len(fails)))
    if not alive:
        L.remove_tree(top)
    return 1 if fails else 0


def check_gone(job, pid, bound):
    """Step 2: the watcher has exited at its next tick, waited for up to `bound` seconds."""
    limit = time.monotonic() + bound
    while pid in job.read_members() and time.monotonic() < limit:
        time.sleep(0.5)


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    parser = argparse.ArgumentParser(prog="adoption.py")
    parser.add_argument("--fragments", action="store_true")
    parser.add_argument("--skip-step", type=int, action="append", default=[], choices=range(1, 6))
    args = parser.parse_args(argv)
    clean = L.build_fixture_env()
    os.environ.clear()
    os.environ.update(clean)
    if args.fragments:
        return check_fragments()
    if not L.NT:
        print("adoption: NOT MEASURED: the fixture's job is a Windows job object, and this host has none")
        return 2
    try:
        return run_adoption(set(args.skip_step))
    except (NotMeasured, L.RowSkipped) as exc:
        print("adoption: NOT MEASURED: %s" % exc)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
