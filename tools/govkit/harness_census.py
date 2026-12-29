#!/usr/bin/env python3
"""harness_census.py — each of gov's own harnesses that spawns the deployer's `apply` says which commit it may install from
(DEPL-dShippedRelease-102).

    python <prefix>/govkit/harness_census.py    # the `install-from census` leg: one line per harness, then the count

`install.from` is `release-tag` by default, so once a release exists `apply` refuses a gov checkout that is past it. A harness
installs whatever commit is checked out, so it sets `GOVKIT_INSTALL_FROM=any-commit` for the runs it spawns. This leg finds the
harnesses by what they call and reds one that does not set it, so a harness added later is seen before the first release.

WHAT IS READ: every tracked `*.py` and `*.sh` under the tool root, but the deployer itself.
  - A `.py` file is a harness where a call takes the verb as a positional string, as `run_in_gov("apply", ...)` does, unless
    `CENSUS_NOT_A_SPAWN` excuses the name called; or where a call `CENSUS_SPAWN_CALLS` names takes it inside an argv written in
    place, a list, a tuple or a sum of them, whose first word is not `git`.
  - A `.sh` file is a harness where a line that is no comment runs the verb on a path to the deployer, or on a variable
    named `GK` or `GOVKIT`.
  - `CENSUS_PAGE_RUNNERS` names the harness whose verb lies in a page, which no reading of its calls finds.

WHAT IT DOES NOT CHECK. An argv built in a variable and passed by name, a verb held in one, a list handed to a helper, a shell
path held in another variable, and an in-process call of the deployer: none is read. Such a file is listed only where another
call of it shows the verb. Otherwise the refusal's own line is what reds it, after the first release. Whether the setting
reaches the run: one assignment anywhere in the file declares the whole file. And a file git does not track yet.

Exit 0 each harness declared · 1 a finding: a harness that does not set it, a `.py` file that does not parse, an excused or a
listed name that is gone, or a census that reads no harness at all · 2 an argument, since it takes none.
"""

from __future__ import annotations

import ast
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
#: The deployer, whose own calls are no harness, and what a harness sets for the runs it spawns.
DEPLOYER, SETTING, VALUE = "govkit.py", "GOVKIT_INSTALL_FROM", "any-commit"
#: The verbs that install from this checkout.
CENSUS_VERBS = ("apply",)
#: The calls that start a process, whose first argument is the argv.
CENSUS_SPAWN_CALLS = ("run", "Popen", "check_output", "check_call", "call")
#: A name whose call takes the word and spawns no deployer, and why.
CENSUS_NOT_A_SPAWN = {
    "get": "it reads a key of a mapping",
    "run_git": "it runs git, whose own `apply` takes a patch",
    "run_fixture_git": "it runs git in a fixture repository, whose own `apply` takes a patch",
}
#: A file beside this one that spawns the deployer with a verb it reads from a page, and why it is listed by name.
CENSUS_PAGE_RUNNERS = {
    "docs_leg.py": "its `--run` runs each command that a help page shows, and two pages show `apply`",
}
SH_SPAWN = re.compile(r"""(?:govkit\.py|\$\{?(?:GOVKIT|GK)\}?)["' ]+(?:%s)\b""" % "|".join(CENSUS_VERBS))
SH_SETTING = re.compile(rf"""\b{SETTING}=["']?{VALUE}\b""")


def read_callee(call) -> str:
    """The last name of what `call` calls, `run` for `subprocess.run`; empty where it is no name."""
    return getattr(call.func, "attr", getattr(call.func, "id", ""))


def read_argv(node) -> list:
    """The words of an argv written in place, a list, a tuple or a sum of them; [] for any other node."""
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return read_argv(node.left) + read_argv(node.right)
    return list(node.elts) if isinstance(node, (ast.List, ast.Tuple)) else []


def check_deployer_spawn(call) -> bool:
    """Whether `call` spawns the deployer with one of `CENSUS_VERBS`, by the two shapes the module's text states."""
    def read_words(nodes):
        """The string literals among `nodes`, None for each other node."""
        return [n.value if isinstance(n, ast.Constant) and isinstance(n.value, str) else None for n in nodes]
    name = read_callee(call)
    if name not in CENSUS_NOT_A_SPAWN and set(CENSUS_VERBS) & set(read_words(call.args)):
        return True
    argv = read_words(read_argv(call.args[0])) if name in CENSUS_SPAWN_CALLS and call.args else []
    return bool(set(CENSUS_VERBS) & set(argv)) and argv[0] != "git"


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


def derive_deployer_spawns(root) -> tuple[dict, list]:
    """`({harness: its source as `check_declared` reads it}, findings)` over the tool root this module stands in, each harness a path
    from `root`, the repository's. A finding is a file that does not parse, or a name of the two tables that is gone."""
    listed = subprocess.run(["git", "-C", str(HERE.parent), "ls-files", "-z", "--full-name", "--", "*.py", "*.sh"],
                            capture_output=True, encoding="utf-8", errors="replace")
    own = HERE.relative_to(root).as_posix()
    sources, called = {}, set()
    findings = [f"git lists no file here: {listed.stderr.strip()}"] if listed.returncode else []
    harnesses = []
    for rel in sorted(filter(None, listed.stdout.split("\0"))):
        path = root / rel
        if rel == f"{own}/{DEPLOYER}" or not path.is_file():
            continue  # a tracked file absent from the working tree is a deletion not staged yet
        if rel.endswith(".sh"):
            text = path.read_text(encoding="utf-8", errors="replace")
            sources[rel] = [line for line in text.splitlines() if not line.lstrip().startswith("#")]
            if any(SH_SPAWN.search(line) for line in sources[rel]):
                harnesses.append(rel)
            continue
        try:
            sources[rel] = ast.parse(path.read_bytes())
        except (SyntaxError, ValueError) as exc:
            findings.append(f"{rel} does not parse, so its calls are not read: {exc}")
            continue
        calls = [node for node in ast.walk(sources[rel]) if isinstance(node, ast.Call)]
        called.update(map(read_callee, calls))
        if any(map(check_deployer_spawn, calls)):
            harnesses.append(rel)
    findings += [f"CENSUS_NOT_A_SPAWN excuses {name}, which no file calls any more: remove its row"
                 for name in CENSUS_NOT_A_SPAWN if name not in called]
    for rel in (f"{own}/{name}" for name in CENSUS_PAGE_RUNNERS):
        if rel in sources:
            harnesses.append(rel)
        else:
            findings.append(f"CENSUS_PAGE_RUNNERS lists {rel}, which is not in the tree: remove its row, or name the file that runs the "
                            f"pages now")
    return {rel: sources[rel] for rel in sorted(set(harnesses))}, findings


def check_harness_declarations(root) -> tuple[dict, list]:
    """`({harness: whether it is declared}, findings)`: the census's own findings, one for each harness that is not declared, and
    one where no harness was read. The page runners are listed by name, so they never stand for a reading that found nothing."""
    harnesses, findings = derive_deployer_spawns(root)
    rows = {rel: check_declared(source) for rel, source in harnesses.items()}
    findings += [f"{rel} spawns the deployer's {' or '.join(CENSUS_VERBS)} and never sets {SETTING} to {VALUE}, so it is refused as soon as "
                 f"a release is behind HEAD: set it in the environment of the runs it spawns" for rel, declared in rows.items() if not declared]
    if not {rel for rel in rows if rel.rsplit("/", 1)[-1] not in CENSUS_PAGE_RUNNERS}:
        findings.append("the census is empty: no file was read to spawn the deployer, so nothing was checked")
    return rows, findings


def main(argv: list[str]) -> int:
    """The leg: one line per harness, one per finding, then the count."""
    if argv:
        print("harness-census: REFUSED · it takes no argument")
        return 2
    root = next((p for p in HERE.parents if (p / ".git").exists()), HERE.parents[1])
    rows, findings = check_harness_declarations(root)
    for rel, declared in rows.items():
        print(f"harness-census: {rel} · {'declared' if declared else 'NOT DECLARED'}")
    for finding in findings:
        print(f"harness-census: RED · {finding}")
    print(f"harness-census: {len(rows)} harness(es) · {len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main(sys.argv[1:]))
