# **Serves:** journal TOOL-aTetheredBrood-7
# **Caused-by:** TOOL-aTetheredBrood-7
"""soak.py — T6: the catalogue's leak shapes launched for a while by three owners of one fixture
repository, two of them killed, and every leftover ended within the bound (TOOL-aTetheredBrood-7 S8,
AC8, AC9).

    python <this file> [--minutes 30] [--launches 200] [--mode reap] [--seed <n>]

EXIT 0 a pass · 1 a leftover outlived the bound, named by shape, owner and age · 2 it could not
measure: an oracle that does not read, fewer launches than asked, or an owner that ended early.

THE FIXTURE is one repository under the temp directory holding a copy of the kit and the catalogue's
template conf with `PROCMON_OWNER_MODE` set to `--mode`, so its registry is its own. THE OWNERS are the
catalogue runner's own fake owner, each under an oracle of its own, imported from `leak_shapes.py`:
owner 1 a session killed at a third of the run, owner 2 a declared launcher killed at two thirds, owner
3 a session that exits at the end. Each owner's watcher is the kit's own, started by `tether.py
register` from this process, outside every owner's oracle. THE LAUNCHES are the catalogue's shapes of
this host in a seeded order, round-robin, spread evenly over the run and over the owners alive; a
shape the harness would stop is stopped as the catalogue stops it, three seconds in.

THE LIFE of a member is the catalogue's: a call that exits by itself ends at its exit, one the harness
stops ends at the stop, and a shape whose row ends with its owner, or keeps it alive or kept while its
owner lives, ends with the owner, as does every launch of the launcher owner, whose children live while
it does. A member belongs to the newest launch of its owner when it is first seen, read every second.
ponytail: attribution by first sight, which holds while one owner's launches are seconds apart; a
member started late by an older launch would be charged to a newer one.

PASS is three facts: no 15 s sample holds a member whose end is older than the conf's bound; the last
sample of every oracle is empty; and the fixture's own processes, watchers included, counted in one
kill-on-close job this process holds, are as many after the last owner's end plus the bound as before
the first owner started. The oracles are closed in a `finally`, which ends only what this run started.
"""
import argparse
import collections
import os
import pathlib
import random
import shutil
import subprocess
import sys
import tempfile
import time
import uuid

REPO = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "tools" / "process-monitor"))
import leak_shapes as L  # noqa: E402  the catalogue, its oracle and its fake owner, never copied
import tether  # noqa: E402

SAMPLE_S = 15
STOP_AFTER_S = 3
CALL_BOUND_S = 60
# The fake owner of a launcher reads its chain once, then serves calls as the catalogue's owner does.
CHAIN = 'os.environ["PROCMON_OWNERS"] = sys.stdin.readline().strip()\n'


class NotMeasured(Exception):
    """The run could not measure what it was asked to."""


class SoakRepo(L.Fixture):
    """The catalogue's fixture over a repository this run made, one per owner, one oracle each."""

    def __init__(self, root, oracle, env):
        self.label, self.top, self.oracle, self.root, self.env = "soak", None, oracle, root, env
        self.common = os.path.realpath(os.path.join(root, ".git"))
        self.home = os.path.join(self.common, "procmon")
        self.owners, self.sessions, self.seen, self.skip, self.procs = set(), [], set(), set(), []


def derive_life(shape, launcher):
    """`owner`, `call` or `stop`: what the end of a member of this launch is."""
    if launcher or shape.alive or shape.ends in ("kill-owner", "owner-exits"):
        return "owner"
    return "call" if shape.ends == "exit" else "stop"


def build_fixture(top, mode, env):
    """The repository, its conf the catalogue's template with the mode set, and the kit copied in."""
    L.build_template(top)
    root = os.path.join(top, "template")
    fix = SoakRepo(root, None, env)
    fix.set_conf("PROCMON_OWNER_MODE", mode)
    kit = os.path.join(root, "tools", "process-monitor")
    shutil.copytree(L.KIT, kit, ignore=shutil.ignore_patterns("__pycache__"))
    return root, kit


def run_register(kit, root, env, *flags):
    done = subprocess.run([sys.executable, os.path.join(kit, "tether.py"), "register", *flags, "--root", root],
                          env=env, capture_output=True, text=True, encoding="utf-8", timeout=CALL_BOUND_S,
                          stdin=subprocess.DEVNULL)
    if done.returncode:
        raise NotMeasured("an owner did not register: %s" % (done.stderr.strip()[-200:] or done.returncode))
    return done.stdout.strip()


def add_owner(fix, kit, label, launcher):
    """One fake owner in its own oracle, registered, with its watcher started outside the oracle."""
    proc = fix.run_gated((CHAIN if launcher else "") + L.OWNER)
    fix.owners.add(proc.pid)
    proc.session, proc.calls = uuid.uuid4().hex, 0
    os.makedirs(os.path.join(fix.root, proc.session, "tasks"))
    if launcher:
        chain = run_register(kit, fix.root, fix.env, "--launcher", "soak", "--pid", str(proc.pid))
        proc.stdin.write(chain + "\n")
        proc.stdin.flush()
        fix.read_beat("launcher.")
    else:
        run_register(kit, fix.root, fix.env, "--session", proc.session, "--pid", str(proc.pid), "--watch")
        fix.read_beat(proc.session)
    return {"label": label, "fix": fix, "proc": proc, "launcher": launcher, "end": None, "ended": False,
            "launches": [], "first": {}}


def run_launch(own, shape, now):
    shell, _out = own["fix"].run_call(own["proc"], shape.command, True)
    got = own["fix"].oracle.read_members().get(shell)
    launch = {"shape": shape, "at": now, "shell": (shell, got[0] if got else None),
              "life": derive_life(shape, own["launcher"]), "end": None if got else now, "stopped": False}
    own["launches"].append(launch)
    return launch


def run_stop(own, launch, at_owner_end=False):
    """End the call the way the catalogue's row does; a launcher kept alive goes with its owner."""
    shape, (pid, start), fix = launch["shape"], launch["shell"], own["fix"]
    launch["stopped"] = True
    if start is None or (shape.ends == "kill-launcher" and bool(shape.alive) != at_owner_end):
        return
    try:
        if shape.ends == "kill-launcher":
            fix.oracle.run_end(pid, start)
        elif shape.ends == "kill-shell":
            fix.run_kill_leader(pid)
        else:
            fix.run_stop(pid)
    except (KeyError, L.RowRed, OSError):
        pass  # what the stop could not reach is left, and the samples read it
    if launch["life"] == "stop" and launch["end"] is None:
        launch["end"] = time.monotonic()


def read_overdue(owners, bound, now):
    """`[(shape, owner, seconds past its end)]` of every member past the bound, attributing new ones."""
    out = []
    for own in owners:
        members = own["fix"].read_members()
        for launch in own["launches"]:
            if launch["life"] == "call" and launch["end"] is None and launch["shell"][1] is not None \
                    and own["fix"].oracle.read_members().get(launch["shell"][0], (None,))[0] != launch["shell"][1]:
                launch["end"] = now
        for pid, (start, _image) in members.items():
            key = (pid, start)
            if key not in own["first"] and own["launches"]:
                own["first"][key] = own["launches"][-1]
            launch = own["first"].get(key)
            ends = [e for e in (own["end"], launch and (own["end"] if launch["life"] == "owner" else launch["end"]))
                    if e is not None]
            if ends and now - min(ends) > bound:
                out.append((launch["shape"].name if launch else "?", own["label"], now - min(ends)))
    return out


def run_soak(args):
    outer = L.JobOracle()  # every process of this run; closed by this process's own end
    outer.add(os.getpid())
    me = os.getpid()
    env = L.build_fixture_env()
    top = tempfile.mkdtemp(prefix="u7sk")
    oracles = []
    try:
        oracles = [L.JobOracle() for _ in range(3)]
        root, kit = build_fixture(top, args.mode, env)
        L.KIT = kit  # the catalogue's commands now name the fixture's copy of the kit
        conf = tether.read_owner_conf(root)
        bound, tick = conf["bound"], conf["tick"]
        start_count = len([p for p in outer.read_members() if p != me])
        owners = [add_owner(SoakRepo(root, oracles[0], env), kit, "owner 1 (session, killed)", False),
                  add_owner(SoakRepo(root, oracles[1], env), kit, "owner 2 (launcher, killed)", True),
                  add_owner(SoakRepo(root, oracles[2], env), kit, "owner 3 (session, exits)", False)]
        host = "windows" if L.NT else "posix"
        shapes = [s for s in L.SHAPES if host in s.hosts]
        random.Random(args.seed).shuffle(shapes)
        span = args.minutes * 60.0
        began = time.monotonic()
        plan = collections.deque((i * span / args.launches, i) for i in range(args.launches))
        ends = {0: span / 3, 1: 2 * span / 3, 2: span}
        print("soak: mode %s · %d launch(es) over %.0f s · seed %d · bound %d s · %d shape(s) of this host" % (
            args.mode, args.launches, span, args.seed, bound, len(shapes)), flush=True)
        done, failed, overdue, next_sample, last = 0, 0, [], began, {}
        while True:
            now = time.monotonic()
            t = now - began
            for n, own in enumerate(owners):
                if not own["ended"] and t >= ends[n]:
                    own["ended"], own["end"] = True, now
                    for launch in own["launches"]:
                        if launch["shape"].ends == "kill-launcher" and launch["shape"].alive:
                            run_stop(own, launch, at_owner_end=True)
                    if n < 2:
                        own["proc"].kill()
                    else:
                        own["fix"].run_ask(own["proc"], quit=True)
                    own["proc"].wait(CALL_BOUND_S)
                    print("owner\t%s ended at %.0f s" % (own["label"], t), flush=True)
                elif not own["ended"] and own["proc"].poll() is not None:
                    raise NotMeasured("%s ended early, at %.0f s" % (own["label"], t))
            while plan and plan[0][0] <= t:
                _at, i = plan.popleft()
                live = [o for o in owners if not o["ended"]]
                if not live:
                    break
                own = live[i % len(live)]
                try:
                    run_launch(own, shapes[i % len(shapes)], now)
                    done += 1
                except (L.RowSkipped, L.RowRed, OSError, ValueError) as exc:
                    failed += 1
                    print("launch\t%d failed: %s" % (i, exc), flush=True)
            for own in owners:
                for launch in own["launches"]:
                    if not launch["stopped"] and launch["life"] != "call" and now - launch["at"] >= STOP_AFTER_S:
                        run_stop(own, launch)
            found = read_overdue(owners, bound, time.monotonic())
            if now >= next_sample:
                next_sample += SAMPLE_S
                last = {o["label"]: len(o["fix"].read_members()) for o in owners}
                overdue += found
                print("sample\t%.0f s · members %s · past the bound %d" % (
                    t, " ".join(str(v) for v in last.values()), len(found)), flush=True)
            fixture = len([p for p in outer.read_members() if p != me])
            if all(o["ended"] for o in owners) and not plan:
                after = t - span
                if (after >= bound and not any(last.values()) and fixture == start_count) \
                        or after > bound + 2 * tick + SAMPLE_S:
                    break
            time.sleep(1)
        last = {o["label"]: len(o["fix"].read_members()) for o in owners}
        overdue += read_overdue(owners, bound, time.monotonic())
        fixture = len([p for p in outer.read_members() if p != me])
    finally:
        for oracle in oracles:
            oracle.remove()
    kills = sum(1 for o in owners[:2] if o["ended"])
    by_owner = collections.Counter(o["label"] for o in owners for _l in o["launches"])
    print("soak: %d launch(es) over %d owner(s), %d ended by a kill · %s" % (
        done, len(owners), kills, " · ".join("%s %d" % kv for kv in by_owner.items())))
    worst = {}
    for shape, label, age in overdue:
        worst[(shape, label)] = max(age, worst.get((shape, label), 0))
    for (shape, label), age in sorted(worst.items()):
        print("LEFTOVER: %s of %s, %.0f s past its end" % (shape, label, age))
    print("soak: last sample %s · fixture processes %d at the start, %d at the end" % (
        " ".join("%d" % v for v in last.values()), start_count, fixture))
    if failed or done < args.launches:
        print("soak: NOT MEASURED: %d of %d launch(es) ran" % (done, args.launches))
        return 2
    red = bool(worst) or any(last.values()) or fixture > start_count
    print("soak: %s" % ("RED" if red else "ok"))
    if not red:
        L.remove_tree(top)
    return 1 if red else 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    parser = argparse.ArgumentParser(prog="soak.py")
    parser.add_argument("--minutes", type=float, default=30)
    parser.add_argument("--launches", type=int, default=200)
    parser.add_argument("--mode", choices=("reap", "report"), default="reap")
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args(argv)
    if args.seed is None:
        args.seed = random.SystemRandom().randrange(1 << 30)
    for name in [n for n in os.environ if n.startswith("GIT_")]:
        del os.environ[name]
    missing = L.derive_missing_host()
    if missing:
        print("soak: NOT MEASURED: %s" % missing)
        return 2
    try:
        return run_soak(args)
    except (NotMeasured, L.RowSkipped, L.RowRed) as exc:
        print("soak: NOT MEASURED: %s" % exc)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
