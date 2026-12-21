# **Serves:** research TOOL-aDietedBar-2
# **Caused-by:** TOOL-aDietedBar-4
"""What one landing's bars cost, read from the records the runner already keeps. Read-only.

Usage: python <this file> <git common dir> [bars|legs|model]
  bars   one line per full bar: verdict, width, legs' wall, what ran after the last leg, the reds
  legs   each leg's median at width 1 and at a wider width, and what a cheap set would have caught
  model  the wall of a close's and a push's leg set under the widths the record compares
The window is fixed below, so a later run over a grown log still answers for the same bars.
"""
import collections
import glob
import heapq
import os
import re
import statistics
import sys

sys.stdout.reconfigure(encoding="utf-8", newline="\n")
SINCE, UNTIL = 1797200000, 1797790000  # 2026-12-13 to 2026-12-20, node d
LEAK = "leak shapes (every leftover ends within its bound)"
MATRIX = "govkit acceptance matrix"
HYGIENE = "memory hygiene"


def read_bars(git_dir):
    with open(git_dir + "/runlog/gates.log", encoding="utf-8", errors="replace") as fh:
        rows = [dict(f.split("=", 1) for f in line.rstrip("\n").split("\t") if "=" in f) for line in fh]
    return [r for r in rows if SINCE < float(r["t"]) < UNTIL and int(r.get("ran") or 0) >= 60]


def read_run_dirs(git_dir):
    found = {}
    for base in [git_dir, *glob.glob(git_dir + "/worktrees/*")]:
        for path in glob.glob(base + "/gate-run/*/"):
            found[os.path.basename(path.rstrip("/\\"))] = path
    return found


def read_keys(path):
    keys = {}
    with open(path, encoding="utf-8", errors="replace") as fh:
        for line in fh:
            cells = line.rstrip("\n").split("\t")
            keys.setdefault(cells[0], cells[1:])
    return keys


def read_legs(run_dir):
    legs = []
    for path in glob.glob(run_dir + "/*.leg"):
        index, _, kind = os.path.basename(path)[:-4].partition(".")
        with open(path, encoding="utf-8", errors="replace") as fh:
            c = fh.read().rstrip("\n").split("\t")
        legs.append(dict(index=int(index), kind=kind or "first", name=c[0], state=c[1],
                         sec=float(c[3]), start=int(c[4]) / 1e9, end=int(c[5]) / 1e9))
    return legs


def derive_wall(seconds, width):
    """Longest-first dispatch over `width` slots, the order the runner's pool takes."""
    slots = [0.0] * width
    for s in sorted(seconds, reverse=True):
        heapq.heapreplace(slots, slots[0] + s)
    return max(slots)


def read_medians(bars, dirs):
    serial, wide = collections.defaultdict(list), collections.defaultdict(list)
    for bar in bars:
        if bar["run"] not in dirs:
            continue
        width = read_keys(dirs[bar["run"]] + "/header")["width"][0]
        for leg in read_legs(dirs[bar["run"]]):
            if leg["kind"] == "first" and leg["state"] == "ok":
                (serial if width == "1" else wide)[leg["name"]].append(leg["sec"])
    return ({n: statistics.median(v) for n, v in serial.items()},
            {n: statistics.median(v) for n, v in wide.items()})


def print_bars(bars, dirs):
    for bar in bars:
        run = dirs.get(bar["run"])
        if not run:
            print(bar["run"][:30], bar["head"][:8], bar["verdict"], "no run record left")
            continue
        legs, header = read_legs(run), read_keys(run + "/header")
        wall = max(x["end"] for x in legs) - min(x["start"] for x in legs)
        after = os.path.getmtime(run + "/verdict") - max(x["end"] for x in legs)
        red = [v[:40] for k, v in bar.items() if k.startswith("fail.")]
        print(header["started"][0][5:16], bar["head"][:8], bar["verdict"], "width", header["width"][0],
              "legs", len({x["index"] for x in legs}), "wall %.0f after %.0f" % (wall, after), red)


def print_legs(bars, dirs):
    serial, wide = read_medians(bars, dirs)
    for name in sorted(serial, key=lambda n: -serial[n])[:30]:
        print("%6.0f %6.0f  %s" % (serial[name], wide.get(name, -1), name))
    print("sum at width 1: %.0f s over %d legs" % (sum(serial.values()), len(serial)))
    for bound in (20, 30, 60, 100):
        cheap = [n for n in serial if serial[n] <= bound]
        print("legs up to %d s: %d, %.0f s at width 1, %.0f s at width 8" % (
            bound, len(cheap), sum(serial[n] for n in cheap), derive_wall([wide.get(n, serial[n]) for n in cheap], 8)))
    for bar in bars:
        if bar["verdict"] != "RED":
            continue
        red = [v for k, v in bar.items() if k.startswith("fail.")]
        own = [n for n in red if n != LEAK]
        print(bar["head"][:8], "red", len(red), "leak shapes", LEAK in red, "caught by the cheap set at 60 s:",
              sum(serial.get(n, 999) <= 60 for n in own), "at 100 s:", sum(serial.get(n, 999) <= 100 for n in own),
              "of", len(own))


def print_model(bars, dirs):
    serial, wide = read_medians(bars, dirs)
    runs = {d["run"]: [x["name"] for x in read_legs(dirs[d["run"]]) if x["kind"] == "first"]
            for d in bars if d["run"] in dirs and d["verdict"] == "GREEN"}
    close = max(runs.values(), key=len)
    push = min(runs.values(), key=len)
    cost = {n: wide.get(n, serial[n]) for n in serial}
    cheap = [n for n in close if serial[n] <= 100]
    for label, names in (("close", close), ("push", push)):
        rest = [n for n in names if n != LEAK]
        alone = serial[LEAK] if LEAK in names else 0
        def derive_after(change=None, drop=()):
            c = dict(cost, **(change or {}))
            return derive_wall([c[n] for n in rest if n not in drop], 8) + alone
        print(label, len(names), "legs")
        print("  width 1, as today: %.0f" % sum(serial[n] for n in names))
        print("  width 8, leak shapes alone after the pool: %.0f" % derive_after())
        print("  the same, matrix halved: %.0f" % derive_after({MATRIX: cost[MATRIX] / 2}))
        print("  the same, matrix and memory hygiene halved: %.0f" % derive_after({MATRIX: cost[MATRIX] / 2, HYGIENE: cost[HYGIENE] / 2}))
        print("  the same, the two scope children skipped: %.0f" % derive_after(drop=[n for n in names if re.search(r"pass checks|positional", n)]))
        print("  mean load per slot at width 8: %.0f" % (sum(cost[n] for n in rest) / 8))
    print("early stop, one slot held by the matrix: cheap legs over 7 slots %.0f; a barrier instead: %.0f + %.0f" % (
        derive_wall([cost[n] for n in cheap], 7), derive_wall([cost[n] for n in cheap], 8),
        derive_wall([cost[n] for n in close if n not in cheap and n != LEAK], 8)))


if __name__ == "__main__":
    root = sys.argv[1]
    found, where = read_bars(root), read_run_dirs(root)
    {"bars": print_bars, "legs": print_legs, "model": print_model}[sys.argv[2] if len(sys.argv) > 2 else "bars"](found, where)
