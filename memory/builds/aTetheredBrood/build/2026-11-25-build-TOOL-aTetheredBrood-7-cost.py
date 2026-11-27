# **Serves:** journal TOOL-aTetheredBrood-7
# **Caused-by:** TOOL-aTetheredBrood-7
"""cost.py — T5: what the two hooks a shell call fires cost at head against a base, in time and in
processes started (TOOL-aTetheredBrood-7 S9, AC10).

    python <this file> --base <sha> [--rounds 60] [--stage-spawn]

EXIT 0 · 1 the throttled path starts more processes at head than at base, or the median added time is
over ADDED_BOUND_MS · 2 it could not measure: no job object here, or a counter that did not move.

`tools/` and `.process-monitor.conf` of the base and of HEAD are extracted by `git archive` into two
fixture repositories under the temp directory. Each round runs, per tree and alternating which tree
goes first, `scratch-guard.js` then `procmon-hook.js` on one fixed harmless payload, the stamp written
fresh first so the report hook takes its throttled path; and once more with no stamp, the first-call
path, printed as information. Per tree it prints the median and the minimum of the pair, and the
median difference.

THE PROCESS HALF IS COUNTED, NOT TIMED. Each hook runs once more per tree in a job of its own, built
and launched by `measure_legs.py`'s `run_leg`, and the kernel's `TotalProcesses` of that job is read
after it ends. The throttled count at head must equal the base's, and the un-throttled count must be
higher, which proves the counter moves. `--stage-spawn` makes the head's report hook start one process
first, the staged break. Every process this starts is in one kill-on-close job this process holds.
"""
import argparse
import io
import json
import os
import pathlib
import statistics
import subprocess
import sys
import tarfile
import tempfile
import time

REPO = pathlib.Path(__file__).resolve().parents[4]
KIT = REPO / "tools" / "process-monitor"
sys.path.insert(0, str(KIT))
sys.path.insert(0, str(REPO / "tools" / "run-gates"))
import leak_shapes as L  # noqa: E402  the oracle that contains this run, and the environment scrub
import measure_legs as M  # noqa: E402  build_job and run_leg, the job a hook is counted in

ADDED_BOUND_MS = 50  # PINNED: the prompt's bound on the median time the two hooks add
HOOKS = ("tools/hooks/scratch-guard.js", "tools/process-monitor/procmon-hook.js")
PAYLOAD = {"hook_event_name": "PostToolUse", "tool_name": "Bash", "tool_input": {"command": "echo ok"}}
SPAWN = "require('child_process').spawnSync(process.execPath, ['-e', '0'])\n"
CALL_BOUND_S = 120


class NotMeasured(Exception):
    """The run could not measure what it was asked to."""


def build_tree(top, name, rev, stage):
    """A repository holding `tools/` and the conf of `rev`: its root."""
    root = os.path.join(top, name)
    data = subprocess.run(["git", "archive", "--format=tar", rev, "tools", ".process-monitor.conf"], cwd=REPO,
                          capture_output=True, timeout=CALL_BOUND_S)
    if data.returncode:
        raise NotMeasured("git archive %s refused: %s" % (rev, data.stderr.decode("utf-8", "replace").strip()))
    with tarfile.open(fileobj=io.BytesIO(data.stdout)) as tar:
        tar.extractall(root, filter="data")
    subprocess.run(["git", "init", "-q", root], check=True, stdin=subprocess.DEVNULL)
    if stage:
        hook = pathlib.Path(root, HOOKS[1])
        text = hook.read_text(encoding="utf-8").replace("'use strict'\n", "'use strict'\n" + SPAWN, 1)
        hook.write_text(text, encoding="utf-8", newline="\n")
    payload = pathlib.Path(top, name + ".json")
    payload.write_text(json.dumps(dict(PAYLOAD, cwd=root)), encoding="utf-8")
    return {"name": name, "root": root, "stamp": os.path.join(root, ".git", "procmon-stamp"),
            "payload": str(payload), "env": dict(os.environ, CLAUDE_PROJECT_DIR=root)}


def set_stamp(tree, fresh):
    if fresh:
        pathlib.Path(tree["stamp"]).write_text("", encoding="utf-8")
        os.utime(tree["stamp"])
    elif os.path.exists(tree["stamp"]):
        os.remove(tree["stamp"])


def run_pair(tree, node, fresh):
    """Milliseconds the two hooks took, one after the other, the stamp set first."""
    set_stamp(tree, fresh)
    data = pathlib.Path(tree["payload"]).read_bytes()
    took = 0.0
    for hook in HOOKS:
        began = time.perf_counter()
        subprocess.run([node, os.path.join(tree["root"], hook)], input=data, cwd=tree["root"], env=tree["env"],
                       capture_output=True, timeout=CALL_BOUND_S)
        took += time.perf_counter() - began
    return took * 1000


def read_count(api, bash, node, tree, hook, fresh):
    """The kernel's total of processes one hook's job held, launched as a leg is."""
    set_stamp(tree, fresh)
    launched = M.run_leg(api, bash, [bash, "-c", 'exec "$1" "$2" < "$3"', "cost", node,
                                     os.path.join(tree["root"], hook), tree["payload"]],
                         tree["env"], tree["root"], subprocess.DEVNULL)
    try:
        if api.WaitForSingleObject(launched["hq"], CALL_BOUND_S * 1000) != M.WAIT_OBJECT_0:
            raise NotMeasured("%s did not end within %d s" % (hook, CALL_BOUND_S))
        return M.read_job_accounting(api, launched["job"])["procs_total"]
    finally:
        launched["proc"].poll()
        api.CloseHandle(launched["hq"])
        api.CloseHandle(launched["job"])


def run_cost(base, rounds, stage):
    job = L.JobOracle()
    job.add(os.getpid())
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    base = subprocess.run(["git", "rev-parse", base], cwd=REPO, capture_output=True, text=True).stdout.strip()
    if not base:
        raise NotMeasured("the base names no commit")
    top = tempfile.mkdtemp(prefix="u7co")
    try:
        trees = [build_tree(top, "base", base, False), build_tree(top, "head", head, stage)]
        node, bash, api = L.resolve_program("node"), L.resolve_bash(), M.resolve_job_backend()
        print("cost: base %s · head %s · %d round(s)%s" % (base[:12], head[:12], rounds,
                                                         " · head staged to spawn" if stage else ""))
        for tree in trees:  # the first start of each tree pays the disk, and is not counted
            run_pair(tree, node, True)
        times = {t["name"]: [] for t in trees}
        cold = {t["name"]: [] for t in trees}
        for n in range(rounds):
            for tree in (trees if n % 2 == 0 else trees[::-1]):
                times[tree["name"]].append(run_pair(tree, node, True))
            for tree in (trees if n % 2 == 0 else trees[::-1]):
                cold[tree["name"]].append(run_pair(tree, node, False))
        for name in ("base", "head"):
            print("time %s\tthrottled median %.1f ms min %.1f ms · first call median %.1f ms min %.1f ms" % (
                name, statistics.median(times[name]), min(times[name]), statistics.median(cold[name]),
                min(cold[name])))
        added = statistics.median([h - b for h, b in zip(times["head"], times["base"])])
        added_cold = statistics.median([h - b for h, b in zip(cold["head"], cold["base"])])
        print("time added\tthrottled median %.1f ms (bound %d ms) · first call median %.1f ms, as information" % (
            added, ADDED_BOUND_MS, added_cold))
        counts = {}
        for tree in trees:
            for hook in HOOKS:
                counts[(tree["name"], hook, True)] = read_count(api, bash, node, tree, hook, True)
            counts[(tree["name"], HOOKS[1], False)] = read_count(api, bash, node, tree, HOOKS[1], False)
        for (name, hook, fresh), n in sorted(counts.items()):
            print("processes %s\t%s %s: %d" % (name, os.path.basename(hook), "throttled" if fresh else "first call", n))
    finally:
        L.remove_tree(top)
    thr = {name: sum(counts[(name, h, True)] for h in HOOKS) for name in ("base", "head")}
    if counts[("head", HOOKS[1], False)] <= counts[("head", HOOKS[1], True)]:
        raise NotMeasured("the first call's count did not rise over the throttled one, so the counter cannot be "
                          "shown to move")
    reds = []
    if thr["head"] != thr["base"]:
        reds.append("the throttled path starts %d process(es) at head and %d at base" % (thr["head"], thr["base"]))
    if added > ADDED_BOUND_MS:
        reds.append("the median added time %.1f ms is over %d ms" % (added, ADDED_BOUND_MS))
    for red in reds:
        print("RED: " + red)
    print("cost: %s · throttled processes base %d head %d · added %.1f ms" % (
        "RED" if reds else "ok", thr["base"], thr["head"], added))
    return 1 if reds else 0


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    parser = argparse.ArgumentParser(prog="cost.py")
    parser.add_argument("--base", required=True)
    parser.add_argument("--rounds", type=int, default=60)
    parser.add_argument("--stage-spawn", action="store_true")
    args = parser.parse_args(argv)
    clean = L.build_fixture_env()
    os.environ.clear()
    os.environ.update(clean)
    if not L.NT:
        print("cost: NOT MEASURED: the process half reads a Windows job object's accounting, and this host has none")
        return 2
    try:
        return run_cost(args.base, max(1, args.rounds), args.stage_spawn)
    except (NotMeasured, L.RowSkipped, M.ProfileRefused, M.LaunchFailed) as exc:
        print("cost: NOT MEASURED: %s" % exc)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
