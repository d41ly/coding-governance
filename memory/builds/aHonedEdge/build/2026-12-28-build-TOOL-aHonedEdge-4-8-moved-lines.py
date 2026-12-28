#!/usr/bin/env python3
"""TOOL-aHonedEdge-4's second count: grade a commit by prove.py with the line numbers of moved places mapped.

**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-15

    python <this file> --check
    python <this file> <the clone of a look> <its starting commit> <planted commit>... --out <file>

A gate that prints `path:123` of a file which the commit touches prints another number once lines above that place come or
go. Here the number of the old output is mapped through the commit's own diff, where the commit left that line as it was.
Every other difference counts as in prove.py, and nothing of prove.py is written. The regrading brief says when this decides.
"""
import argparse
import json
import pathlib
import re
import sys
import time

ROOT = next(folder for folder in pathlib.Path(__file__).resolve().parents if (folder / ".git").exists())
sys.path.insert(0, str(ROOT / "tools" / "improve"))
import prove  # noqa: E402  the shipped grader


def derive_moved_line(line, hunks):
    """Return the new number of an old line that stands outside every hunk, or None for a line the commit changed."""
    shift = 0
    for start, count, _, came in hunks:
        if count and start <= line < start + count:
            return None
        if line >= start + count if count else line > start:  # git numbers a pure insertion by the line before it
            shift += came - count
    return line + shift


def render_moved(text, hunks):
    """Return a text with each `path:number` of a touched file mapped; the number of a changed line stays as it is."""
    for path, rows in hunks.items():
        def render_place(hit, rows=rows):
            moved = derive_moved_line(int(hit[2]), rows)
            return hit[0] if moved is None else f"{hit[1]}{moved}"
        text = re.sub(rf"((?<![\w./~-]){re.escape(path)}:)(\d+)(?!\d)", render_place, text)
    return text


def run_mapped(argv):
    """Grade the planted commits one after another on one bench and write a row for each."""
    shipped, compare = prove.run_new_side, prove.scan_difference

    def run_new_side(bench, command, old):
        """The shipped function, with a comparison that maps the old side first."""
        names = prove.read_git_paths(bench["new"], "diff-tree", "-r", "-z", "--no-renames", "--name-only",
                                     bench["sha"]["old"], bench["sha"]["new"])
        hunks = prove.read_hunks(bench, names)

        def scan_mapped(was, now, clocks=frozenset()):
            if (found := compare(was, now, clocks)) is None:
                return None
            left = [(name, render_moved(text, hunks)) for name, text in was["left"]]
            return compare({**was, "stdout": render_moved(was["stdout"], hunks), "stderr": render_moved(was["stderr"], hunks),
                            "left": left}, now, clocks)
        prove.scan_difference = scan_mapped
        try:
            return shipped(bench, command, old)
        finally:
            prove.scan_difference = compare
    prove.run_new_side = run_new_side
    rows = {}
    with prove.build_scratch_dir(str(pathlib.Path(argv.clone).parent / "m")) as made:
        bench = prove.build_bench(argv.clone, made, argv.start, argv.start)
        for commit in argv.commits:
            begun = time.monotonic()
            found = prove.measure_commit(argv.clone, commit, bench=bench)
            rows[commit] = {"proven": found["proven"], "verdicts": found["verdicts"], "reason": found["reason"],
                            "seconds": round(time.monotonic() - begun, 1)}
            print(commit[:10], json.dumps(rows[commit]), flush=True)
            pathlib.Path(argv.out).write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8", newline="\n")


def run_check():
    """The cases of the mapping; a wrong one ends with an assertion."""
    came, gone, both = [(10, 0, 11, 6)], [(10, 2, 9, 0)], [(3, 1, 3, 3), (20, 4, 22, 1)]
    cases = [(came, 10, 10), (came, 11, 17), (gone, 9, 9), (gone, 10, None), (gone, 11, None), (gone, 12, 10),
             (both, 2, 2), (both, 3, None), (both, 4, 6), (both, 23, None), (both, 24, 23)]
    for hunks, line, wanted in cases:
        assert derive_moved_line(line, hunks) == wanted, (hunks, line, wanted, derive_moved_line(line, hunks))
    path = "a/b.py"
    hunks = {path: came}
    assert render_moved(f"{path}:11 x · {path}:9", hunks) == f"{path}:17 x · {path}:9"
    for same in (f"c/{path}:11", f"{path}: 11", "a/bxpy:11", "count 11"):  # another file, no place, no such file, a figure
        assert render_moved(same, hunks) == same, same
    assert render_moved(f"{path}:10", {path: gone}) == f"{path}:10"  # the commit changed that line, so the number stays
    print(f"moved-lines: {len(cases) + 6} cases as wanted")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    parser.add_argument("clone", nargs="?")
    parser.add_argument("start", nargs="?")
    parser.add_argument("commits", nargs="*")
    parser.add_argument("--out")
    parser.add_argument("--check", action="store_true")
    options = parser.parse_args()
    if options.check:
        run_check()
    elif options.start and options.commits and options.out:
        run_mapped(options)
    else:
        parser.error("name a clone, a start, the commits and --out, or --check")
