# **Serves:** research TOOL-dIndexedDesign-14
# **Caused-by:** TOOL-dIndexedDesign-14
r"""The design pilot of the `bug-class-intent` replay: which way of naming a build's bug classes is worth the full run.

Usage, from the repository root:
  python <this file> cases                  # the blind cases the pilot hands its agents, one JSON line
  python <this file> history <before>       # that commit's index, each class with how often earlier reviews confirmed it
  python <this file> score [<results>]      # every design's figures, cut to its first 1, 2, 3 and 5 names
Exit 0; 2 with one line on a usage error.

THE SLICE is SLICE cases of the frozen cases file, in the order of the sha256 of their ids, among those a scout can read
whole (specs of at most MAX_SPEC_KB) and that at least MIN_PRIOR reviews precede. AN EARLIER REVIEW is one of the frozen
file's whose record is in the tree at `before`, so no count holds a finding made after the case's build began.
WHAT IT DOES NOT CHECK: that an agent read nothing beyond its prompt, or that a review found every class its diff holds.
"""
import collections
import hashlib
import json
import pathlib
import subprocess
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve()
REPO = next(d for d in HERE.parents if (d / ".git").exists())
CASES = HERE.with_name("2026-12-26-build-TOOL-dIndexedDesign-14-replay-cases.json")
CORPUS = HERE.with_name("2026-12-26-build-TOOL-dIndexedDesign-14-replay-corpus.py")
RESULTS = HERE.with_name(HERE.stem + "-results.json")
SLICE, MAX_SPEC_KB, MIN_PRIOR, CUTS = 24, 200, 10, (1, 2, 3, 5)


def read_git(*argv, stdin=None):
    return subprocess.run(["git", "-C", str(REPO), *argv], input=stdin, capture_output=True, encoding="utf-8", check=True).stdout


def read_record(path):
    """The JSON of a record that opens with `//` head lines."""
    return json.loads("".join(line for line in pathlib.Path(path).open(encoding="utf-8") if not line.startswith("//")))


def read_cases():
    return read_record(CASES)


def derive_prior(cases, before):
    """The cases whose review is already in the tree at `before`."""
    held = set(read_git("ls-tree", "-r", "-z", "--name-only", before, "--", "memory/builds").split("\0"))
    return [c for c in cases if c["review"] in held]


def measure_confirmed(prior):
    return collections.Counter(name for c in prior for name in c["confirmed"])


def measure_spec_kb(case):
    sizes = read_git("cat-file", "--batch-check=%(objectsize)", stdin="\n".join(case["input"]["spec"]) + "\n").split()
    return sum(map(int, sizes)) / 1024


def derive_slice(cases):
    out = []
    for case in sorted(cases, key=lambda c: hashlib.sha256(c["id"].encode()).hexdigest()):
        if len(out) < SLICE and measure_spec_kb(case) <= MAX_SPEC_KB and len(derive_prior(cases, case["before"])) >= MIN_PRIOR:
            out.append(case)
    return out


def print_history(before):
    cases = read_cases()
    prior = derive_prior(cases, before)
    seen = measure_confirmed(prior)
    rows = subprocess.run([sys.executable, str(CORPUS), "index", before], capture_output=True, encoding="utf-8", check=True).stdout.splitlines()
    print(f"{len(prior)} earlier reviews. Each line: how many of them confirmed the class, then the class.")
    for row in sorted(rows, key=lambda r: -seen[r.split(" — ", 1)[0]]):
        print(f"{seen[row.split(' — ', 1)[0]]:>3} · {row}")


def print_scores(path):
    cases = read_cases()
    part = derive_slice(cases)
    results = read_record(path)
    picks = {"anchor ranking (today)": {c["id"]: c["anchor"] for c in part}, "most confirmed so far": {}}
    for c in part:
        seen = measure_confirmed(derive_prior(cases, c["before"]))
        picks["most confirmed so far"][c["id"]] = sorted((n for n in c["classes"] if seen[n]), key=lambda n: (-seen[n], n))
    for arm, rows in results.items():
        picks[arm], bad = {}, []
        for c in part:
            row = rows.get(c["id"])
            names = [r.get("name") for r in row["classes"]] if isinstance(row, dict) and isinstance(row.get("classes"), list) else None
            if names is None or len(names) > 5 or any(n not in c["classes"] for n in names):
                bad.append(c["id"])
            picks[arm][c["id"]] = [n for n in dict.fromkeys(names or []) if n in c["classes"]][:5]
        print(f"{arm}: {len(part) - len(bad)} of {len(part)} valid" + (": not " + ", ".join(bad) if bad else ""))
    print(f"{len(part)} cases, {sum(c['control'] for c in part)} of them controls, {sum(len(c['confirmed']) for c in part)} confirmed classes")
    for name, by in picks.items():
        cells = []
        for k in CUTS:
            named = sum(len(by[c["id"]][:k]) for c in part)
            hits = sum(len(set(by[c["id"]][:k]) & set(c["confirmed"])) for c in part)
            cells.append(f"@{k} {hits}/{named} {100 * hits / named if named else 0:.1f}%")
        print(f"{name:26} " + " | ".join(cells))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    args = sys.argv[1:]
    if args == ["cases"]:
        print(json.dumps([{"id": c["id"], "input": c["input"]} for c in derive_slice(read_cases())], ensure_ascii=False))
    elif args[:1] == ["history"] and len(args) == 2:
        print_history(args[1])
    elif args[:1] == ["score"] and len(args) < 3:
        print_scores(args[1] if args[1:] else RESULTS)
    else:
        print("usage: cases | history <before> | score [<results>]", file=sys.stderr)
        raise SystemExit(2)
