#!/usr/bin/env python3
"""wait.py — wait for one condition, in one process, and always end at a declared bound.

gov:kit process-monitor@0.27

Contract: memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-4.md

    wait.py --bound <s> [--every <s>] (--exists <path> | --matches <path> <regex> | -- <command>...)

Exit 0 the condition is met, 124 the bound passed, 2 a bad call. The condition is tried at once, then
each `--every` seconds, and once more at the bound.

    --exists    the path exists.
    --matches   a Python regular expression matches a line of the file. The file is read on from where
                the last try stopped, the last unended line again, and from the start when it shrank.
    -- command  the command exits 0. Its three streams are the null device, and it is killed at the
                bound. What it had started in turn is not ended here.

A file or text condition starts no process. An absent file is a wait and not an error. No text of the
file is printed. WHAT IT DOES NOT BOUND: one try of a regular expression whose own cost explodes.
"""
import argparse
import math
import os
import re
import shutil
import subprocess
import sys
import time


def check_condition(cond, deadline):
    """One try of `cond`, the parsed call and where its last read stopped -> whether it is met."""
    if cond["exists"] is not None:
        return os.path.exists(cond["exists"])
    if cond["command"]:
        left = deadline - time.monotonic()
        if left <= 0:
            return False  # nothing is started only to be killed
        try:
            return subprocess.run(cond["command"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL, timeout=left).returncode == 0
        except subprocess.TimeoutExpired:
            return False
    path, pattern = cond["matches"]
    if not os.path.isfile(path):
        cond["offset"] = 0
        return False
    try:
        with open(path, "rb") as fh:
            if os.fstat(fh.fileno()).st_size < cond["offset"]:
                cond["offset"] = 0
            fh.seek(cond["offset"])
            for raw in fh:
                if pattern.search(raw.decode("utf-8", errors="replace").rstrip("\r\n")):
                    return True
                if raw.endswith(b"\n"):
                    cond["offset"] += len(raw)
                if time.monotonic() > deadline:
                    break
    except OSError:
        return False
    return False


def run_wait(cond, bound, every):
    """Try until met or the bound -> (met, seconds taken)."""
    start = time.monotonic()
    deadline = start + bound
    while True:
        last = time.monotonic() >= deadline
        if check_condition(cond, deadline):
            return True, time.monotonic() - start
        if last:
            return False, time.monotonic() - start
        time.sleep(min(every, max(0.0, deadline - time.monotonic())))


def main(argv):
    ap = argparse.ArgumentParser(prog="wait.py", allow_abbrev=False,
                                 usage="wait.py --bound <s> [--every <s>] (--exists <path> | "
                                       "--matches <path> <regex> | -- <command>...)")
    ap.add_argument("--bound", type=float, required=True)
    ap.add_argument("--every", type=float, default=1.0)
    ap.add_argument("--exists")
    ap.add_argument("--matches", nargs=2)
    cut = argv.index("--") if "--" in argv else len(argv)
    args, command = ap.parse_args(argv[:cut]), argv[cut + 1:]
    if not (math.isfinite(args.bound) and args.bound > 0):
        ap.error("--bound must be a finite number above 0")
    if not (math.isfinite(args.every) and args.every >= 0.1):
        ap.error("--every must be a finite number of at least 0.1")
    if sum((args.exists is not None, args.matches is not None, bool(command))) != 1:
        ap.error("name one condition: --exists, --matches or -- <command>")
    cond = {"exists": args.exists, "matches": None, "command": command, "offset": 0}
    if args.exists is not None:
        what = "exists %s" % args.exists
    elif args.matches is not None:
        try:
            cond["matches"] = (args.matches[0], re.compile(args.matches[1]))
        except re.error as exc:
            ap.error("--matches: %s is not a regular expression: %s" % (args.matches[1], exc))
        what = "matches %s %s" % tuple(args.matches)
    else:
        found = shutil.which(command[0])
        if found is None:
            ap.error("the command %s resolves to no program" % command[0])
        cond["command"] = [found] + command[1:]
        what = "command %s" % " ".join(command)
    met, took = run_wait(cond, args.bound, args.every)
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    print("wait: %s: %s, after %.1f s" % (what, "met" if met else "not met", took))
    return 0 if met else 124


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
