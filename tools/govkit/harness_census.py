#!/usr/bin/env python3
"""harness_census.py — each of gov's own harnesses that has the deployer install or adopt says which commit it may install from
(DEPL-dShippedRelease-102, its plants and its pin DEPL-dShippedRelease-119).

    python <prefix>/govkit/harness_census.py               # the `install-from census` leg: the plants, then one line per harness
    python <prefix>/govkit/harness_census.py --selftest    # the plants alone, one line each

`install.from` is `release-tag` by default, so once a release exists `apply`, `adopt` and `update` refuse a gov checkout that is past it,
and those are the verbs read for (DEPL-dShippedRelease-106 S8). A harness
installs whatever commit is checked out, so it sets `GOVKIT_INSTALL_FROM=any-commit` for the runs it spawns. This leg finds the
harnesses by what they call and reds one that does not set it, so a harness added later is seen before the first release.

WHAT IS READ: every tracked `*.py` and `*.sh` under the tool root, but the deployer itself.
  - A `.py` file is a harness where a call takes a verb as a positional string, as `run_in_gov("apply", ...)` does, unless
    `CENSUS_NOT_A_SPAWN` excuses the name called; or where a call `CENSUS_SPAWN_CALLS` names takes it inside an argv written in
    place, by its place or as `args=`: a list, a tuple or a sum with one in it, whose first word is not `git`, the word itself or a
    name spelled so, spliced or not (DEPL-dShippedRelease-138 S38). Any other tool's argv is read as a spawn of the deployer.
  - A `.sh` file is a harness where a line that is no comment runs one of those verbs on a path to the deployer, or on a variable
    named `GK` or `GOVKIT`, unless `CENSUS_NOT_A_HARNESS` excuses the file (DEPL-dShippedRelease-125 S2).
  - `CENSUS_PAGE_RUNNERS` names the harness whose verb lies in a page, which no reading of its calls finds.

THE READING IS GRADED FIRST, by the leg itself. `CENSUS_PLANTS` holds one planted `.py` file for each spelling and `CENSUS_SH_PLANTS` one
planted `.sh` file, and each has to read as its row says. `CENSUS_PINNED` holds the harnesses whose calls the reading is known to find, and
each has to be listed. A harness that joins later needs no row there: it is listed by what it calls.

WHAT IT DOES NOT CHECK. An argv built in a variable and passed by name, a verb held in one, a list handed to a helper, a shell
path held in another variable, and an in-process call of the deployer: none is read. Such a file is listed only where another
call of it shows the verb. Otherwise the refusal's own line is what reds it, after the first release. Whether the setting
reaches the run: one assignment anywhere in the file declares the whole file. And a file git does not track yet.

Exit 0 each harness declared · 1 a finding: a harness that does not set it, a `.py` file that does not parse, an excused or a
listed name that is gone, a plant that does not read as its row says, a pinned harness that is not listed, or a census that reads no
harness at all · 2 any argument but `--selftest`.
"""

from __future__ import annotations

import ast
import fnmatch
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
#: The deployer, whose own calls are no harness, and what a harness sets for the runs it spawns.
DEPLOYER, SETTING, VALUE = "govkit.py", "GOVKIT_INSTALL_FROM", "any-commit"
#: The verbs that ask which commit of this checkout they may install from.
CENSUS_VERBS = ("apply", "adopt", "update")
#: The calls that start a process, whose first argument is the argv. A copy of `SUBPROCESS_FNS` of the gate-lint kit's
#: `encoding_posture.py`, since a kit imports no sibling. `_extract_git_argv` of this kit's selftest reads argvs too, but for the flags of
#: a call of git, and not for a verb (DEPL-dShippedRelease-138 S49).
CENSUS_SPAWN_CALLS = ("run", "Popen", "check_output", "check_call", "call")
#: A name whose call takes the word and spawns no deployer, and why.
CENSUS_NOT_A_SPAWN = {
    "get": "it reads a key of a mapping",
    "run_git": "it runs git, whose own `apply` takes a patch",
    "run_fixture_git": "it runs git in a fixture repository, whose own `apply` takes a patch",
    "check_case": "it is given what a case read, a disposition of the placement of a request among it",
    "write_disposition": "it writes the disposition record of a placement, whose word `adopt` is",
    "run_tool": "it runs a program of its own kit, whose verb `adopt` is",
}
#: A file beside this one that spawns the deployer with a verb it reads from a page, and why it is listed by name.
CENSUS_PAGE_RUNNERS = {
    "docs_leg.py": "its `--run` runs each command that a help page shows, and two pages show `apply`",
}
#: A shell file that holds the call and is no harness, from the tool root, and why. One that no longer holds it is a finding.
CENSUS_NOT_A_HARNESS = {
    "push-main.sh": "the lander runs `update` over gov's own tree, which source mode answers ahead of the commit's check",
    "push-main.test.sh": "it holds the lander's call as text, which it compares and never runs",
}
#: One planted file for each spelling: its text, how it has to read, and the rule that decides it. None sets the variable.
CENSUS_PLANTS = (
    ('run_in_gov("apply", "--target", t)', "undeclared", "a helper handed the verb"),
    ('subprocess.run([py, gov, "update"])', "undeclared", "an argv in a call that starts a process"),
    ('subprocess.run([py, gov, "adopt", "--target", t])', "undeclared", "an argv in a call that starts a process"),
    ('subprocess.run([sys.executable, gov, "apply"])', "undeclared", "an argv in a call that starts a process"),
    ('Popen((sys.executable, gov, "apply"))', "undeclared", "an argv in a call that starts a process"),
    ('run(base + ["apply"])', "undeclared", "a sum with an argv written in place in it"),
    ('run(args=[py, gov, "apply"])', "undeclared", "an argv in a call that starts a process"),
    ('run([*base, "apply"])', "undeclared", "an argv that opens on a splice of another name"),
    ('run(["kubectl", "apply"])', "undeclared", "any other tool's argv"),
    ('subprocess.run(["git", "apply", patch])', "not listed", "an argv whose first word is `git`"),
    ('run([*git, "apply"])', "not listed", "an argv whose first word is a name spelled `git`"),
    ('run(git + ["apply"])', "not listed", "an argv whose first word is a name spelled `git`"),
    ('rows.append(["apply", 1])', "not listed", "a list in a call that starts no process"),
    ('write_fixture(["apply"])', "not listed", "a list in a call that starts no process"),
    ('conf.get("apply")', "not listed", "a name CENSUS_NOT_A_SPAWN excuses"),
    ('run_git(repo, "apply", patch)', "not listed", "a name CENSUS_NOT_A_SPAWN excuses"),
    ('run_fixture_git(repo, "apply", patch)', "not listed", "a name CENSUS_NOT_A_SPAWN excuses"),
    ('check_case("adopt", got, 1)', "not listed", "a name CENSUS_NOT_A_SPAWN excuses"),
    ('write_disposition(root, build, "adopt")', "not listed", "a name CENSUS_NOT_A_SPAWN excuses"),
    ('run_tool(root, core, "adopt", "census")', "not listed", "a name CENSUS_NOT_A_SPAWN excuses"),
)
#: The same for a shell file, each a line of one.
CENSUS_SH_PLANTS = (
    ('python "$gov/govkit.py" update', "undeclared", "a verb after a path to the deployer"),
    ('"$PY" "$GK" apply', "undeclared", "a verb after a variable of the deployer's name"),
    ('"$PY" "${GOVKIT}" adopt --target "$T"', "undeclared", "a verb after a variable of the deployer's name"),
    ('# python "$gov/govkit.py" update', "not listed", "a comment line"),
    ('python "$gov/govkit.py" check', "not listed", "a verb that installs nothing"),
)
#: The harnesses whose calls the reading is known to find, each a pattern from the tool root; `*/` is the folder of another kit.
CENSUS_PINNED = (*(f"{HERE.name}/{name}" for name in ("matrix.py", "selftest.py", "upgrade_steps.py", "upgrade_walk.py",
                                                      "fixtures/retired_edits.py", "fixtures/stale_edges.py")),
                 "*/check_policy.py")
SH_SPAWN = re.compile(rf"""(?:govkit\.py|\$\{{?(?:GOVKIT|GK)\}}?)["' ]+(?:{"|".join(CENSUS_VERBS)})\b""")
SH_SETTING = re.compile(rf"""\b{SETTING}=["']?{VALUE}\b""")


def read_callee(call) -> str:
    """The last name of what `call` calls, `run` for `subprocess.run`; empty where it is no name."""
    return getattr(call.func, "attr", getattr(call.func, "id", ""))


def read_argv(node) -> list:
    """The words of an argv written in place, a list, a tuple or a sum of them; any other node is one word, itself."""
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return read_argv(node.left) + read_argv(node.right)
    return list(node.elts) if isinstance(node, (ast.List, ast.Tuple)) else [node]


def check_deployer_spawn(call) -> bool:
    """Whether `call` spawns the deployer with one of `CENSUS_VERBS`, by the two shapes the module's text states."""
    def read_words(nodes):
        """The string literals among `nodes`, None for each other node."""
        return [n.value if isinstance(n, ast.Constant) and isinstance(n.value, str) else None for n in nodes]
    name = read_callee(call)
    if name not in CENSUS_NOT_A_SPAWN and set(CENSUS_VERBS) & set(read_words(call.args)):
        return True
    if name not in CENSUS_SPAWN_CALLS:
        return False
    argv = [word for given in (*call.args[:1], *(kw.value for kw in call.keywords if kw.arg == "args")) for word in read_argv(given)]
    if not set(CENSUS_VERBS) & set(read_words(argv)):
        return False
    first = argv[0].value if isinstance(argv[0], (ast.Starred, ast.Constant)) else argv[0]   # a splice's name, or a literal's word
    return getattr(first, "id", first) != "git"


def check_declared(source) -> bool:
    """Whether `source`, a parsed `.py` file or the lines of a `.sh` one, sets the variable to the value a harness needs: by a
    keyword argument, by a key of a mapping, or by an assignment. A docstring that names it declares nothing."""
    if isinstance(source, list):
        return any(SH_SETTING.search(line) for line in source)
    pairs = []
    for node in ast.walk(source):
        if isinstance(node, ast.Call):
            pairs += [(kw.arg, kw.value) for kw in node.keywords]
        elif isinstance(node, ast.Dict):
            pairs += [(getattr(key, "value", None), value) for key, value in zip(node.keys, node.values)]
        elif isinstance(node, ast.Assign):
            pairs += [(getattr(t.slice, "value", None), node.value) for t in node.targets if isinstance(t, ast.Subscript)]
    return any(key == SETTING and getattr(value, "value", None) == VALUE for key, value in pairs)


def read_harness_source(rel, data) -> tuple:
    """`(source, names, spawns)` of the file `rel` whose bytes are `data`: its source as `check_declared` reads it, the names a `.py`
    file calls, and whether it spawns the deployer. A `.py` file that does not parse raises."""
    if rel.endswith(".sh"):
        lines = data.decode("utf-8", errors="replace").splitlines()
        source = [line for line in lines if not line.lstrip().startswith("#")]
        return source, set(), any(SH_SPAWN.search(line) for line in source)
    source = ast.parse(data)
    calls = [node for node in ast.walk(source) if isinstance(node, ast.Call)]
    return source, set(map(read_callee, calls)), any(map(check_deployer_spawn, calls))


def derive_deployer_spawns(root) -> tuple[dict, list]:
    """`({harness: its source as `check_declared` reads it}, findings)` over the tool root this module stands in, each harness a path
    from `root`, the repository's. A finding is a file that does not parse, or a name of the three tables that is gone."""
    listed = subprocess.run(["git", "-C", str(HERE.parent), "ls-files", "-z", "--full-name", "--", "*.py", "*.sh"],
                            capture_output=True, encoding="utf-8", errors="replace")
    own = HERE.relative_to(root).as_posix()
    excused = {(HERE.parent / name).relative_to(root).as_posix(): name for name in CENSUS_NOT_A_HARNESS}
    sources, called = {}, set()
    findings = [f"git lists no file here: {listed.stderr.strip()}"] if listed.returncode else []
    harnesses = []
    for rel in sorted(filter(None, listed.stdout.split("\0"))):
        path = root / rel
        if rel == f"{own}/{DEPLOYER}" or not path.is_file():
            continue  # a tracked file absent from the working tree is a deletion not staged yet
        try:
            sources[rel], names, spawns = read_harness_source(rel, path.read_bytes())
        except (SyntaxError, ValueError) as exc:
            findings.append(f"{rel} does not parse, so its calls are not read: {exc}")
            continue
        called |= names
        if spawns and not excused.pop(rel, ""):
            harnesses.append(rel)
    findings += [f"CENSUS_NOT_A_SPAWN excuses {name}, which no file calls any more: remove its row"
                 for name in CENSUS_NOT_A_SPAWN if name not in called]
    findings += [f"CENSUS_NOT_A_HARNESS excuses {name}, which spawns the deployer no more: remove its row" for name in excused.values()]
    for rel in (f"{own}/{name}" for name in CENSUS_PAGE_RUNNERS):
        if rel in sources:
            harnesses.append(rel)
        else:
            findings.append(f"CENSUS_PAGE_RUNNERS lists {rel}, which is not in the tree: remove its row, or name the file that runs the "
                            f"pages now")
    return {rel: sources[rel] for rel in sorted(set(harnesses))}, findings


def check_census_plants() -> tuple[dict, list]:
    """`({planted text: how it reads}, findings)`, one finding for each plant of the two tables that does not read as its row says."""
    rows, findings = {}, []
    for name, (text, want, rule) in [("plant.py", row) for row in CENSUS_PLANTS] + [("plant.sh", row) for row in CENSUS_SH_PLANTS]:
        source, _, spawns = read_harness_source(name, text.encode())
        rows[text] = "not listed" if not spawns else "declared" if check_declared(source) else "undeclared"
        if rows[text] != want:
            findings.append(f"a planted file holding `{text}` reads {rows[text]}, and it has to read {want}, as {rule}: repair the reading")
    return rows, findings


def check_harness_declarations(root) -> tuple[dict, list]:
    """`({harness: whether it is declared}, findings)`: the census's own findings, one for each harness that is not declared, and
    one for each pinned harness that is not listed, and one where no harness was read. The page runners are listed by name, so they never
    stand for a reading that found nothing."""
    harnesses, findings = derive_deployer_spawns(root)
    rows = {rel: check_declared(source) for rel, source in harnesses.items()}
    findings += [f"{rel} spawns the deployer's {', '.join(CENSUS_VERBS[:-1])} or {CENSUS_VERBS[-1]} and never sets {SETTING} to {VALUE}, so it is refused as soon as "
                 f"a release is behind HEAD: set it in the environment of the runs it spawns" for rel, declared in rows.items() if not declared]
    beside = [(root / rel).relative_to(HERE.parent).as_posix() for rel in rows]
    findings += [f"CENSUS_PINNED holds {pin}, which the census does not list: repair the reading if that file still spawns the deployer, "
                 f"and remove its row if it does not" for pin in CENSUS_PINNED if not fnmatch.filter(beside, pin)]
    if not {rel for rel in rows if rel.rsplit("/", 1)[-1] not in CENSUS_PAGE_RUNNERS}:
        findings.append("the census is empty: no file was read to spawn the deployer, so nothing was checked")
    return rows, findings


def main(argv: list[str]) -> int:
    """The plants, and without `--selftest` the leg after them: one line per harness, one per finding, then the count."""
    if argv not in ([], ["--selftest"]):
        print("harness-census: REFUSED · it takes `--selftest` or no argument")
        return 2
    plants, misread = check_census_plants()
    if argv:
        for text, reading in plants.items():
            print(f"harness-census: plant · {text} · {reading}")
    for finding in misread:
        print(f"harness-census: RED · {finding}")
    print(f"harness-census: {len(plants)} plant(s) · {len(misread)} finding(s)")
    if argv:
        return 1 if misread else 0
    root = next((p for p in HERE.parents if (p / ".git").exists()), HERE.parents[1])
    rows, findings = check_harness_declarations(root)
    for rel, declared in rows.items():
        print(f"harness-census: {rel} · {'declared' if declared else 'NOT DECLARED'}")
    for finding in findings:
        print(f"harness-census: RED · {finding}")
    print(f"harness-census: {len(rows)} harness(es) · {len(findings)} finding(s)")
    return 1 if misread or findings else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv[1:]))
