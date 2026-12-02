#!/usr/bin/env python3
"""check-slow-suites.py — every slow self-test carries the owner's opt-in block (TOOL-aWarnedSuite-2).

    python <this file>      # exit 0 clean · 1 a finding · 2 REFUSING: an input it cannot read

THE SLOW SET IS DERIVED HERE, AND ONLY HERE. A ROW is a line of the self-test runner's `--list`, the
declared population resolved by its one reader, as the remote CI's `held-plan` job reads it. A row is
SLOW when its name is a manifest leg the merge bar holds (`subject` kit or `chunk` selftests) whose
`ceiling` is a number above `DIRECT_CHECK_BOUND`, or when its name is no manifest leg and its budget
is above that bound. A row's SCRIPT is the first word of its argv carrying a `/`, the rule
`derive_flag_suites` uses. The bound is read from check-spec-tokens.py beside this file, so no fourth
copy of it exists; this checker is gov-only, so that import reaches nothing an adopter lacks.

SIX ARMS. Forward: a `.py` slow script carries the `suite_grant_py` block and a line calling
`check_suite_grant(` outside it; any other slow script carries the `check_suite_grant` block and a
column-0 call `check_suite_grant "${0##*/}" ` outside it. Reverse: every carrier is a slow script, a
member of RUNNERS or a member of CANONICALS, because a block in a fast suite refuses a direct check
an agent may run. Runners: each member of RUNNERS carries the shell block. Parse: every shell
carrier passes `bash -n`, because a slow suite refuses before bash reaches a broken line under an
agent, so only the owner's run and the CI would see it red. Column: every opening marker a carrier
holds sits at column 0 of its own marker line, because an opener pasted into a quoted range pattern
breaks the quoting and lets the pattern match itself. Both came from one injector paste
(TOOL-aWarnedSuite-2, the closing review's blocker). Refusal: a missing canonical, an unparsable
`--list` row, a count mismatch or an empty slow set exits 2.

WHAT IT DOES NOT CHECK. Placement: that the call comes before the suite's first work, or that a
Python call sits in the right branch. The `unset CLAUDECODE` line. The coverage clause, which is
prose. A suite whose real cost outgrew the bound while its ceiling or budget did not. Byte identity
of the copies, which is the resolve-python self-test's parity table. A runner nobody added to
RUNNERS: the reverse arm reds a carrier nobody declared, but a new runner carrying no block is
invisible. A Python carrier's syntax, and anything `bash -n` cannot see: an error that only a run
reaches, or a line that parses but means something else. A closing marker off column 0.
"""
import importlib.util
import json
import os
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent

# The sibling-kit resolution (TOOL-aRepatriatedFork-2 S3), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test.
# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir

# The runners that carry the shell block, files of the run-gates kit, and the two canonicals, files of
# gov's lib dir.
RUNNERS = ("run-gates.sh", "run-selftests.sh", "run-held-wsl.sh")
CANONICALS = ("suite-grant.sh", "suite_grant.py")
# The `--list` grammar, the one the remote CI's `held-plan` job parses.
LIST_ROW = re.compile(r"^  (\S.*?) +([0-9]+)s  (\S.*)$")
LIST_TAIL = re.compile(r"^run-selftests: ([0-9]+) row\(s\), ")


class Refusal(Exception):
    """An input this checker cannot read; `main` prints it and exits 2."""


def read_list_rows(text):
    """The `--list` rows as `(name, budget, argv)`, and the count its tail line declares. A line
    that is neither a row nor the tail, a missing tail, or a count that differs refuses."""
    rows, declared = [], None
    for line in text.splitlines():
        tail = LIST_TAIL.match(line)
        if tail:
            declared = int(tail.group(1))
            continue
        row = LIST_ROW.match(line)
        if row is None:
            raise Refusal("a --list row the pattern cannot parse: %r" % line)
        rows.append((row.group(1), int(row.group(2)), row.group(3)))
    if declared is None:
        raise Refusal("--list printed no 'run-selftests: <n> row(s)' line to count against")
    if declared != len(rows):
        raise Refusal("--list declares %d row(s) and %d parsed" % (declared, len(rows)))
    return rows, declared


def derive_slow_set(legs, rows, bound):
    """`{script: [row names]}` over the slow rows, by the rule in this file's header."""
    by_name = {l.get("name"): l for l in legs}
    slow = {}
    for name, budget, argv in rows:
        leg = by_name.get(name)
        if leg is not None:
            held = leg.get("subject") == "kit" or leg.get("chunk") == "selftests"
            ceiling = leg.get("ceiling")
            if not held or isinstance(ceiling, bool) or not isinstance(ceiling, (int, float)) or ceiling <= bound:
                continue
        elif budget <= bound:
            continue
        script = next((w for w in argv.split() if "/" in w), None)
        if script is not None:
            slow.setdefault(script, []).append(name)
    return slow


def scan_block_carriers(root, stems):
    """`{stem: set(paths)}`: one `git grep -l` per stem's opening marker over `*.sh`, `*.py` and
    `.githooks/*`, repo-relative and forward-slashed."""
    found = {}
    for stem in stems:
        r = subprocess.run(["git", "grep", "-l", "-E", "^# >>> %s( |$)" % re.escape(stem), "--",
                            "*.sh", "*.py", ".githooks/*"], cwd=root, capture_output=True)
        if r.returncode not in (0, 1):
            raise Refusal("git grep for the %s marker exited %d" % (stem, r.returncode))
        found[stem] = {p for p in r.stdout.decode("utf-8", "replace").splitlines() if p}
    return found


def read_outside_block(path, stem):
    """The lines of <path> outside every `<stem>` block."""
    out, inside = [], False
    for line in pathlib.Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        if line.startswith("# >>> " + stem):
            inside = True
        elif inside and line.startswith("# <<< " + stem):
            inside = False
        elif not inside:
            out.append(line)
    return out


def check_carriers(root, slow, carriers, runners, canonicals, stems):
    """The findings of the forward, reverse and runner arms."""
    sh_stem, py_stem = stems
    findings = []
    for script in sorted(slow):
        names = ", ".join(slow[script])
        py = script.endswith(".py")
        stem = py_stem if py else sh_stem
        if script not in carriers[stem]:
            findings.append("slow-suites: %s (%s) carries no opt-in block" % (script, names))
            continue
        lines = read_outside_block(os.path.join(root, script), stem)
        if py:
            called = any("check_suite_grant(" in l and not l.lstrip().startswith(("#", "def ")) for l in lines)
        else:
            called = any(l.startswith('check_suite_grant "${0##*/}" ') for l in lines)
        if not called:
            findings.append("slow-suites: %s (%s) carries the opt-in block and no call to check_suite_grant"
                            % (script, names))
    declared = set(slow) | set(runners) | set(canonicals)
    for path in sorted(carriers[sh_stem] | carriers[py_stem]):
        if path not in declared:
            findings.append("slow-suites: %s carries the opt-in block outside the slow set, so a direct "
                            "check there would be refused" % path)
    for path in runners:
        if path not in carriers[sh_stem]:
            findings.append("slow-suites: the runner %s carries no opt-in block" % path)
    return findings


def check_carrier_parse(bash, root, paths):
    """The parse arm: each shell carrier under `bash -n`, named with bash's first error line. One
    process per carrier: a single bash looping `bash -n` forks one each anyway, and measured slower."""
    findings = []
    for path in sorted(p for p in paths if not p.endswith(".py")):
        r = subprocess.run([bash, "-n", path], cwd=root, capture_output=True, encoding="utf-8",
                           errors="replace")
        if r.returncode != 0:
            first = next((l for l in r.stderr.splitlines() if l.strip()), "exit %d" % r.returncode)
            findings.append("slow-suites: %s does not parse under bash -n: %s" % (path, first))
    return findings


def check_marker_columns(root, paths, stems):
    """The column arm: an opening `# >>> <stem>` marker anywhere but column 0 of its own line."""
    opener = re.compile(r"# >>> (%s)(?=\s|$)" % "|".join(re.escape(s) for s in stems))
    findings = []
    for path in sorted(paths):
        text = pathlib.Path(root, path).read_text(encoding="utf-8", errors="replace")
        for n, line in enumerate(text.splitlines(), 1):
            for m in opener.finditer(line):
                if m.start():
                    findings.append("slow-suites: %s:%d holds the %s opening marker at column %d, off its "
                                    "own marker line" % (path, n, m.group(1), m.start()))
    return findings


def main(argv):
    if argv:
        print("usage: python check-slow-suites.py", file=sys.stderr)
        return 2
    try:
        root = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, capture_output=True,
                              text=True, encoding="utf-8").stdout.strip()
        if not root:
            raise Refusal("this checker sits in no git work tree")
        try:
            lib = resolve_kit_dir("lib", "suite-grant.sh", HERE)
            rg = resolve_kit_dir("run-gates", "run-selftests.sh", HERE)
        except LookupError as exc:
            raise Refusal(str(exc))

        def derive_rel(p):
            return pathlib.Path(os.path.relpath(p, root)).as_posix()

        canonicals = [lib / f for f in CANONICALS]
        stems = []
        for c in canonicals:
            if not c.is_file():
                raise Refusal("the canonical %s is missing, so its stem and its carriers cannot be read" % derive_rel(c))
            first = next((l for l in c.read_text(encoding="utf-8").splitlines() if l.startswith("# >>> ")), "")
            if not first.split()[2:]:
                raise Refusal("the canonical %s carries no '# >>> ' marker line" % derive_rel(c))
            stems.append(first.split()[2])
        spec = importlib.util.spec_from_file_location("check_spec_tokens_bound", HERE / "check-spec-tokens.py")
        tokens = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(tokens)
        bound = tokens.DIRECT_CHECK_BOUND
        spec = importlib.util.spec_from_file_location("resolve_bash_lib", lib / "resolve_bash.py")
        rb = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(rb)
        runner = rg / "run-selftests.sh"
        bash = rb.scan_bash(str(runner))[0]
        if not bash:
            raise Refusal("no bash can see %s" % derive_rel(runner))
        env = dict(os.environ)
        env.pop("GATE_LEGS", None)
        listed = subprocess.run([bash, str(runner), "--list"], cwd=root, capture_output=True, env=env)
        if listed.returncode != 0:
            raise Refusal("%s --list exited %d" % (derive_rel(runner), listed.returncode))
        rows, _ = read_list_rows(listed.stdout.decode("utf-8", "replace").replace("\r", ""))
        legs = json.loads((HERE / "gate-legs.json").read_text(encoding="utf-8"))
        slow = derive_slow_set(legs, rows, bound)
        if not slow:
            raise Refusal("the slow set is empty, so every arm would pass by grading nothing")
        carriers = scan_block_carriers(root, stems)
    except (Refusal, OSError, ValueError, AttributeError) as exc:
        print("slow-suites: REFUSING — %s" % exc)
        return 2
    runners = [derive_rel(rg / f) for f in RUNNERS]
    findings = check_carriers(root, slow, carriers, runners, [derive_rel(c) for c in canonicals], stems)
    findings += check_carrier_parse(bash, root, carriers[stems[0]])
    findings += check_marker_columns(root, carriers[stems[0]] | carriers[stems[1]], stems)
    for f in findings:
        print(f)
    nrows = sum(len(v) for v in slow.values())
    npy = sum(1 for s in slow if s.endswith(".py"))
    print("slow-suites: %d slow row(s) over %d script(s) (%d shell, %d Python), %d runner(s), bound %ss "
          "from check-spec-tokens.py — %s" % (nrows, len(slow), len(slow) - npy, npy, len(runners), bound,
                                              "%d finding(s)" % len(findings) if findings else "OK"))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
