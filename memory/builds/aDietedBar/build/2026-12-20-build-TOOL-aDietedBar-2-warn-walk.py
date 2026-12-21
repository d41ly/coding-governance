# **Serves:** research TOOL-aDietedBar-2
# **Caused-by:** TOOL-aDietedBar-4
"""Answer every warned subject of one bar's verdict in one process, and compare with that verdict.

Usage: python <this file> <run dir of a bar>, from the root of a checkout. Read-only.
The runner starts one Python process per subject for the same answers (`scan_leg_warnings`).
"""
import concurrent.futures
import os
import pathlib
import sys
import time

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8", newline="\n")
sys.path.insert(0, os.path.join("tools", "memory-tree"))
import routed_commits as rc  # noqa: E402

with open(os.path.join(sys.argv[1], "verdict"), encoding="utf-8") as fh:
    rows = [line.rstrip("\n").split("\t") for line in fh if line.startswith("warn.")]
recorded = {r[3]: r[4].strip() for r in rows}
started = time.time()
repo = pathlib.Path(".").resolve()
conf = rc.load_conf(repo)
families = rc.extract_families(conf)
root = (conf.get("MEMORY_ROOT") or "memory").strip("/ ")
listing = rc.run_git(repo, "ls-tree", "-r", "-z", "--name-only", "HEAD").decode("utf-8", "replace")
specced, _ = rc.load_spec_paths(repo, [p for p in listing.split("\0") if p], root, families)
pattern = rc.build_id_re(families)


def read_unit(path):
    log = ["--no-merges", "HEAD", "--", f":(literal){path}"]
    for commit in rc.read_commits(repo, log, ("Pass",), run=lambda at, a: rc.run_git(at, *a)):
        for unit in rc.derive_attribution(commit, "union", pattern):
            if unit in specced:
                return unit
    return ""


with concurrent.futures.ThreadPoolExecutor(8) as pool:
    answers = dict(zip(recorded, pool.map(read_unit, recorded)))
same = sum(answers[p] == recorded[p] for p in recorded)
print("%d warnings, %d subjects, %.1f s, same answer on %d" % (len(rows), len(recorded), time.time() - started, same))
