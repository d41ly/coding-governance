# **Serves:** research TOOL-dIndexedDesign-14
# **Caused-by:** TOOL-dIndexedDesign-14
r"""The corpus of the `bug-class-intent` replay: closed code reviews, each as it stood before its build (S2 of the spec).

Usage, from the repository root:
  python <this file> write [--root <repo>] [--out <cases file>]   # derive the cases at HEAD and write them
  python <this file> check [<cases file>] [--root <repo>]         # derive them again at the recorded commit and compare
  python <this file> index <before>                               # the bug-class index of the cases read at that commit
The cases file stands beside this one as `<date>-build-TOOL-dIndexedDesign-14-replay-cases.json`. Exit 0; 1 where `check`
finds a case that differs, naming it; 2 with one `replay-corpus: <reason>` line on a usage error or an empty population.

THE POPULATION is every record tracked at the recorded commit whose binding line opens `diff-review` and which meets
three conditions, each exclusion counted by its reason: its appendix parses and has a `classes` column; it reads a
range that resolves here and commits something outside the memory root; and a unit it serves has a spec at `before`.
`before` is the parent of the range's first commit, on the first-parent line, that touches a path outside the memory
root, so a default branch merged into the range never supplies it.

A CASE holds `id`, the review's file name; `review`; `before`; `confirmed`, the class names in its confirmed rows'
`classes` cells, a token no catalogue ever named left out and counted; `anchor`, the first five names of
`gotchas.py`'s `derive_class_ranking` over the range's changed paths; `control`, true where `confirmed` is empty;
`classes`, the names of the index both arms rank, every `kind: class` record at `before` less the gated ones; and
`input`, what a scout is handed: `spec`, each `<before>:<path>`, and `index`, the command printing `name — description`
for each name of `classes`. The command stands in place of the text because the replay harness takes its cases as an
argument a session writes out, and the text of every index is megabytes.

THE GATED SET is read once per case and passed to both arms: the names whose `derive_gate_status` reads `gated`, over
the records at `before` and the leg manifest and plants of the tree this runs in, so a gate that lands or lapses later
makes `check` name the cases it moves.

WHAT IT DOES NOT CHECK: that a review found every class its diff holds, that a recorded range is the one the review
read, or that a served unit of a spec named after several units is found by any but the first.
"""
import collections
import importlib.util
import json
import pathlib
import re
import subprocess
import sys

sys.dont_write_bytecode = True          # the instrument writes nothing in the worktree but its cases file
HERE = pathlib.Path(__file__).resolve()
REPO = next(d for d in HERE.parents if (d / ".git").exists())
CASES = HERE.with_name(HERE.name.replace("-replay-corpus.py", "-replay-cases.json"))
ANCHOR_CUT = 5
AT_LINE = re.compile(r"^// population at ([0-9a-f]{40})$", re.M)


class Problem(Exception):
    """A usage error or a population that cannot be read."""


def load_tool(rel):
    """The module at `tools/<rel>` of the checkout this file stands in."""
    path = REPO / "tools" / rel
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("corpus_" + path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


gotchas, tree_lib, scorer = map(load_tool, ("memory-tree/gotchas.py", "memory-tree/tree_lib.py", "workflows/replay_scorer.py"))


def read_git(root, *argv, answers=False):
    """One git command's stdout at `root`; None on a non-zero exit where `answers`, else a Problem naming it."""
    p = subprocess.run(["git", "-C", str(root), *argv], capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode and not answers:
        raise Problem(f"git {argv[0]} exited {p.returncode}: {(p.stderr.strip().splitlines() or ['no stderr'])[0]}")
    return None if p.returncode else p.stdout


def read_reviews(root, conf, at):
    """`[(path, text, served ids)]`, by path, of every record at `at` whose binding line opens `diff-review`."""
    memory = conf["MEMORY_ROOT"]
    listed = (read_git(root, "grep", "-lzF", scorer.SERVES_PREFIX, at, "--", memory, answers=True) or "").split("\0")
    paths = sorted(name.partition(":")[2] for name in listed if name)
    alternation, out = tree_lib._id_alternation(conf), []
    for (_rev, path), text in tree_lib.read_blobs_at(root, [(at, p) for p in paths]).items():
        head = tree_lib.extract_head_lines(text)["head"] if text else []
        bound = next((m["rest"] for m in map(tree_lib.BIND_RE.match, head) if m and m["key"] == "Serves"), "")
        if bound.split()[:1] == ["diff-review"]:
            out.append((path, text, tree_lib._expand_ids(bound.split("<!--")[0].strip()[len("diff-review"):], alternation, str(root))[0]))
    return out


def read_confirmed_rows(text):
    """`(rows, None)`, the appendix's confirmed rows, or `(None, why)` where it does not parse or has no `classes` column."""
    rows, why = scorer.parse_appendix_rows(text)
    if why:
        return None, why.partition(":")[0]
    table = text.replace("\r\n", "\n").split(scorer.APPENDIX_HEADING, 1)[1].lstrip().split("\n", 1)[0]
    return (rows, None) if "classes" in [c.strip() for c in table.split("|")] else (None, "no classes column")


def read_snapshot(root, memory, text):
    """`(before, changed paths)` of the range a review's text records, or `(None, why)`."""
    span = scorer.extract_range(text)
    if span is None:
        return None, "no range"
    if any(read_git(root, "rev-parse", "--verify", "-q", sha + "^{commit}", answers=True) is None for sha in span):
        return None, "a range naming no commit here"
    first = read_git(root, "log", "--reverse", "--first-parent", "--format=%H", "..".join(span), "--", ".", f":(exclude){memory}").split()
    if not first:
        return None, "a range with no commit outside the memory root"
    before = read_git(root, "rev-parse", "--verify", first[0] + "^").strip()
    return before, [p for p in read_git(root, "diff", "--no-renames", "--name-only", "-z", "..".join(span)).split("\0") if p]


def read_index_classes(root, conf, before):
    """`(records, gated names, unparsed count)` of the catalogue at `before`, the gated set graded in this tree."""
    records, unparsed = gotchas.load_records_at(str(root), conf["MEMORY_ROOT"], before)
    held = [r for r in records if r["kind"] == "class"]
    legs = gotchas.load_leg_names(str(root), conf) if any(r.get("gate") for r in held) else None
    blobs = gotchas.read_plant_blobs(str(root), records)
    return records, {r["name"] for r in held if gotchas.derive_gate_status(r, legs, blobs)[0] == "gated"}, len(unparsed)


def derive_cases(root, at):
    """`(cases, counts, unparsed)` at `at`: the cases by review path, the exclusions by reason, and the most catalogue
    records any one `before` holds that did not parse."""
    conf = gotchas.load_conf(str(root))
    memory, reviews = conf["MEMORY_ROOT"], read_reviews(root, conf, at)
    known = {r["name"] for r in gotchas.load_records_at(str(root), memory, at)[0]}
    counts, catalogues, specs, cases = collections.Counter(considered=len(reviews)), {}, {}, []
    for path, text, served in reviews:
        rows, why = read_confirmed_rows(text)
        before, changed = read_snapshot(root, memory, text) if rows is not None else (None, why)
        if before is None:
            counts[changed] += 1
            continue
        if before not in catalogues:
            catalogues[before] = read_index_classes(root, conf, before)
            specs[before] = [p for p in read_git(root, "ls-tree", "-r", "-z", "--name-only", before, "--", f"{memory}/builds/").split("\0")
                             if "/spec/" in p]
        want = re.compile(r"/spec/\d{4}-\d{2}-\d{2}-spec-(?:%s)(?:-[^/]*)?\.md$" % "|".join(map(re.escape, served or ["-"])))
        held = [f"{before}:{p}" for p in specs[before] if want.search(p)]
        if not held:
            counts["no served unit with a spec before the build"] += 1
            continue
        records, gated, _unparsed = catalogues[before]
        index = [r["name"] for r in records if r["kind"] == "class" and r["name"] not in gated]
        tokens = dict.fromkeys(t for row in rows for t in (row["classes"] or "").split())
        confirmed = [t for t in tokens if t in known or t in index]
        counts["tokens that name no class"] += len(tokens) - len(confirmed)
        ranked, _cut = gotchas.derive_class_ranking(records, gotchas.normalise_paths(str(root), changed), memory, gated)
        cases.append({"id": pathlib.PurePosixPath(path).stem, "review": path, "before": before, "confirmed": confirmed,
                      "anchor": [h[2] for h in ranked[:ANCHOR_CUT]], "control": not confirmed, "classes": index,
                      "input": {"spec": held, "index": f"python {HERE.relative_to(REPO).as_posix()} index {before}"}})
    return cases, counts, max((row[2] for row in catalogues.values()), default=0)


def print_population(cases, counts, unparsed):
    """The population's lines: considered, each exclusion, then the cases, the controls and what the anchor scores."""
    tokens = counts.pop("tokens that name no class", 0)
    print(f"replay-corpus: {counts.pop('considered')} diff-review record(s) considered")
    for why, n in counts.most_common():
        print(f"  excluded {n}: {why}")
    print(f"replay-corpus: {len(cases)} case(s), {sum(c['control'] for c in cases)} of them control(s); {tokens} `classes` "
          f"token(s) name no class; at most {unparsed} record(s) of one catalogue did not parse")
    print("replay-corpus: the anchor's top five — " + scorer.measure_class_picks(cases, {c["id"]: c["anchor"] for c in cases})[2])


def write_cases(root, out):
    """Derive the cases at HEAD and write them, one case per line under the record's three head lines."""
    at = read_git(root, "rev-parse", "HEAD").strip()
    cases, counts, unparsed = derive_cases(root, at)
    if not cases:
        raise Problem(f"no review at {at[:8]} meets the three conditions, so there is no corpus: "
                      + " · ".join(f"{n} {why}" for why, n in counts.items()))
    body = ",\n".join(json.dumps(c, ensure_ascii=False) for c in cases)
    out.write_text(f"// **Serves:** research TOOL-dIndexedDesign-14\n// **Caused-by:** TOOL-dIndexedDesign-14\n"
                   f"// population at {at}\n[\n{body}\n]\n", encoding="utf-8", newline="\n")
    print_population(cases, counts, unparsed)
    return 0


def read_cases(path):
    """`(commit, cases)` of a cases file."""
    if not path.is_file():
        raise Problem(f"no cases file {path}")
    hit = AT_LINE.search(path.read_text(encoding="utf-8"))
    if hit is None:
        raise Problem(f"{path} holds no `// population at <sha>` line, so there is nothing to derive it at")
    return hit.group(1), scorer.read_case_list(str(path))


def check_cases(root, path):
    """Derive the cases again at the file's own commit and name each one that differs, with the keys that do."""
    at, held = read_cases(path)
    want, _counts, _unparsed = derive_cases(root, at)
    ours, theirs, bad = {c["id"]: c for c in held}, {c["id"]: c for c in want}, 0
    for cid in dict.fromkeys([*theirs, *ours]):
        mine, derived = ours.get(cid), theirs.get(cid)
        if mine == derived:
            continue
        bad += 1
        if mine is None or derived is None:
            print(f"replay-corpus: case {cid}: {'not in the file' if mine is None else 'in the file and not derived'}")
            continue
        keys = [k for k in dict.fromkeys([*derived, *mine]) if mine.get(k) != derived.get(k)]
        print(f"replay-corpus: case {cid}: {', '.join(keys)} differ(s)" + (
            f"; `before` is {mine.get('before')}, and the tree before the build is {derived['before']}" if "before" in keys else ""))
    print(f"replay-corpus: {len(held)} case(s) checked at {at[:8]}, {bad} differ(s)")
    return 1 if bad else 0


def print_index(root, before):
    """The `name — description` line of each class the cases read at `before` rank."""
    case = next((c for c in read_cases(CASES)[1] if c["before"] == before), None)
    if case is None:
        raise Problem(f"no case reads the catalogue at {before}")
    said = {r["name"]: r["description"] for r in gotchas.load_records_at(str(root), gotchas.load_conf(str(root))["MEMORY_ROOT"], before)[0]}
    for name in case["classes"]:
        print(f"{name} — {said[name]}")
    return 0


def main(argv):
    args, options = list(argv), {"--root": REPO, "--out": CASES}
    for name in options:
        if name in args:
            at = args.index(name)
            if at + 1 == len(args):
                raise Problem(f"{name} takes a path")
            options[name] = pathlib.Path(args[at + 1]).resolve()
            del args[at:at + 2]
    if args == ["write"]:
        return write_cases(options["--root"], options["--out"])
    if args[:1] == ["check"] and len(args) < 3:
        return check_cases(options["--root"], pathlib.Path(args[1]).resolve() if args[1:] else CASES)
    if args[:1] == ["index"] and len(args) == 2:
        return print_index(options["--root"], args[1])
    raise Problem("usage: write [--root <repo>] [--out <file>] | check [<cases file>] [--root <repo>] | index <before>")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    try:
        raise SystemExit(main(sys.argv[1:]))
    except (Problem, gotchas.Problem, scorer.Refusal, OSError) as exc:
        print(f"replay-corpus: {exc}", file=sys.stderr)
        raise SystemExit(2)
