#!/usr/bin/env python3
"""step.py — the `step —` announcement: which step, item and role gov is about to take, and why
(TOOL-dWellOiledMachine-26).

    python step.py <slug>                    the line for the position's answer; exit 0, 2 on a refusal
    python step.py --fixture [--plant <case>] AC1 to AC5 over a scratch install; exit 0 held, 1 missed

THE LINE, `step — <build> · <step> · <item> · <role> · <why> · writes <set>`, is the charter fence's
`step` shape and is never typed here. For an `act` answer of `<loop kit>/position.py <slug> --json`,
`render_step_line` fills it: `build` the slug, `item` the answer's `next.item`, `step` and `set` that
item's declared `step` and resolved `allowance` as `<loop kit>/loop_lib.py declaration --item <tag> --json`
prints them, `role` the slot of a `role:<slot>` actor or the actor as declared, `why` the engine's
`reason`. The fill is the roles kit's `handoff.py shape-line step --doc <governing doc>`, the doc the
`CHARTER` key of `.memory-tree.conf` names (`AGENTS.md` where none), its list marker cut, so a value
holding ` · ` reads `, ` and cannot add a field. Every sibling verb runs as a bounded process found by
the inline `resolve_kit_dir`, since a kit imports no sibling kit; one that refuses, or a kit not
found, refuses the line, exit 2, naming it on stderr. Any other answer prints the terminal line
`next.py --tail <slug>` prints, `next — none · <answer> · <reason>`, and nothing of its own;
`invalid-input` exits 2 after it.

THE LOG. While the build's `attendance` value adds `announce`, the supervisor writes each line through
`write_step_announce` before the act it precedes: `<utc> <line> · attendance <value>` appended to
`<git-common-dir>/gov/announce/<slug>.log`, the line printed. The beginning of attendance writes the
position's line once with ` · begins` (supervise.py's `read_announce_value`).

WHAT IT DOES NOT CHECK: that the owner sees the line, which the session client tailing the log owns
(TOOL-dWellOiledMachine-25); that the item's declaration is the one the act will run under, since the
declaration is read at the announcement and the act starts after it.
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import remove_tree  # noqa: E402  the kit's read-only-safe tree removal
import launch  # noqa: E402  (its inline resolve_kit_dir; a kit imports no sibling kit)
import next as next_verb  # noqa: E402  (the terminal line `next.py --tail` prints)
import supervise  # noqa: E402  (run_kit_tool, resolve_common_dir, read_utc_now)

SAY = "step"
SLUG_RE = re.compile(r"[A-Za-z0-9_-]+")
ATTENDANCE_RE = re.compile(r"breakpoints: attendance · (\S+) · adds ([^·]*?)(?: · .*)?")
LOGGED_RE = re.compile(r".* · attendance (\S+)")


class StepRefused(ValueError):
    """No line: a sibling verb refused or was not found, or the answer did not read."""


def read_charter_path(repo) -> pathlib.Path:
    """The governing doc: the `CHARTER` value of `<repo>/.memory-tree.conf`, `AGENTS.md` where none."""
    try:
        text = (pathlib.Path(repo) / ".memory-tree.conf").read_text(encoding="utf-8")
    except OSError:
        text = ""
    m = re.search(r"^CHARTER=[\"']?([^\"'\s]+)", text, re.M)
    return pathlib.Path(repo) / (m[1] if m else "AGENTS.md")


def run_sibling_verb(here, home, anchor, args, cwd):
    """A sibling kit's verb -> its stdout; StepRefused naming the verb and its last stderr line otherwise."""
    rc, out, err = supervise.run_kit_tool(here, home, anchor, args, cwd)
    if rc:
        why = (err.strip().splitlines() or [f"exit {rc}"])[-1]
        raise StepRefused(f"{anchor} {args[0]} refused · {why}")
    return out


def read_position(slug, here=HERE, repo="."):
    """`<loop kit>/position.py <slug> --json`'s object, its `invalid-input` answer included; StepRefused
    where it printed none."""
    rc, out, err = supervise.run_kit_tool(here, "loop", "position.py", [slug, "--json"], repo)
    try:
        pos = json.loads(out) if out.strip() else None
    except ValueError:
        pos = None
    if not isinstance(pos, dict):
        why = (err.strip().splitlines() or [f"exit {rc}"])[-1]
        raise StepRefused(f"position.py printed no answer · {why}")
    return pos


def render_step_line(position, item, definition, here=HERE):
    """S2: the `step` shape of the governing doc `definition` filled from the engine's `act` answer
    `position` and the item's resolved declaration `item`, its list marker cut; StepRefused naming the
    refusal of `handoff.py shape-line`, a doc with no `step` shape among them."""
    nxt = position.get("next") or {}
    actor = str(nxt.get("actor") or "")
    fields = {"build": position.get("slug"), "step": item.get("step"), "item": nxt.get("item"),
              "role": actor[len("role:"):] if actor.startswith("role:") else actor,
              "why": position.get("reason"), "set": item.get("allowance")}
    args = ["shape-line", "step", "--doc", str(definition)]
    for name, value in fields.items():
        args += ["--field", f"{name}={'' if value is None else value}"]
    out = run_sibling_verb(here, "roles", "handoff.py", args, pathlib.Path(definition).parent)
    line = out.strip().splitlines()[0] if out.strip() else ""
    return line[2:] if line.startswith("- ") else line


def derive_step_line(slug, position, here=HERE, repo="."):
    """S3: the line for `position`, any answer: the `step —` line for `act`, else the terminal
    `next — none · <answer> · <reason>`; StepRefused where no line can be composed."""
    if position.get("answer") != "act":
        return next_verb.render_terminal_line(position.get("answer"), position.get("reason"))
    tag = (position.get("next") or {}).get("item")
    if not tag:
        raise StepRefused("the act answer names no item")
    out = run_sibling_verb(here, "loop", "loop_lib.py", ["declaration", "--item", tag, "--json", "--root", str(repo)],
                           repo)
    try:
        item = json.loads(out)
    except ValueError as exc:
        raise StepRefused(f"loop_lib.py declaration printed no object · {exc}") from exc
    return render_step_line(dict(position, slug=slug), item, read_charter_path(repo), here)


def read_attendance_line(text):
    """S4: `(value, adds)` of the `breakpoints: attendance ·` line of `breakpoints.py list`'s output;
    `("unattended", [])` where it prints none, which it does under a value adding nothing."""
    for ln in text.splitlines():
        m = ATTENDANCE_RE.fullmatch(ln.strip())
        if m:
            return m[1], m[2].split()
    return "unattended", []


def resolve_announce_log(slug, repo) -> pathlib.Path:
    if not SLUG_RE.fullmatch(slug or ""):
        raise ValueError(f"{slug!r} is no build slug")
    return supervise.resolve_common_dir(repo) / "gov" / "announce" / f"{slug}.log"


def write_step_announce(slug, line, value, repo="."):
    """S4: `<utc> <line> · attendance <value>` appended to the slug's announce log, then the line printed."""
    path = resolve_announce_log(slug, repo)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"{supervise.read_utc_now()} {line} · attendance {value}\n")
    print(line, flush=True)


def read_last_announce(slug, repo="."):
    """S5: the `attendance` value of the slug's last announce line; None where no line exists."""
    try:
        lines = resolve_announce_log(slug, repo).read_text(encoding="utf-8").splitlines()
    except OSError:
        return None
    m = LOGGED_RE.fullmatch(lines[-1]) if lines else None
    return m[1] if m else None


def print_step_line(slug, here=HERE, repo="."):
    """The verb: the line for the position's answer -> 0, or 2 on a refusal or an `invalid-input` answer."""
    try:
        pos = read_position(slug, here, repo)
        line = derive_step_line(slug, pos, here, repo)
    except StepRefused as exc:
        print(f"{SAY}: refused · {exc}", file=sys.stderr)
        return 2
    print(line)
    return 2 if pos.get("answer") == "invalid-input" else 0


# ------------------------------------------------------------------------------------------ the fixture
FX = "fx"
FX_REASON = "unit TOOL-fx-1 is designed and unbuilt"
FX_LINE = f"step — fx · step.build · item.build.unit · gov-builder · {FX_REASON} · writes product"
FX_DECLARATION = {"tag": "item.build.unit", "actor": "role:gov-builder", "step": "step.build", "allowance": "product"}
FX_ANNOUNCE = "breakpoints: attendance · announce · adds announce ask-live · ask-live: stand-in dFurnishedOrders\n"
FX_STEP_SHAPE = "- `step — <build> · <step> · <item> · <role> · <why> · writes <set>`\n"
FX_DOC = ("# fixture charter\n\n<!-- microformats -->\n"
          "- `next — <item tag|none>[ · unit <unit> · actor <actor> · key <instance key>][ · <answer> · <reason>]`\n"
          + FX_STEP_SHAPE + "<!-- /microformats -->\n")
# The loop kit's three verbs, each answering what the plant wrote beside it.
FX_STUBS = {
    "position.py": "import pathlib, sys\nt = (pathlib.Path(__file__).parent / 'position.json').read_text()\n"
                   "print(t)\nsys.exit(2 if '\"invalid-input\"' in t else 0)\n",
    "loop_lib.py": "import json, pathlib, sys\nd = json.loads((pathlib.Path(__file__).parent / 'declaration.json')"
                   ".read_text())\nif sys.argv[3] != d['tag']:\n    sys.exit('loop: declaration · no [[item]] row "
                   "declares ' + sys.argv[3])\nprint(json.dumps(d, sort_keys=True))\n",
    "breakpoints.py": "import pathlib\nprint((pathlib.Path(__file__).parent / 'list.txt').read_text(), end='')\n",
}


def write_fixture_plant(top, position=None, declaration=None, listed=None, doc=None):
    loop = top / HERE.parent.name / launch.resolve_kit_dir("loop", "position.py", HERE).name
    for name, value in (("position.json", position), ("declaration.json", declaration)):
        if value is not None:
            (loop / name).write_text(json.dumps(value), encoding="utf-8")
    if listed is not None:
        (loop / "list.txt").write_text(listed, encoding="utf-8")
    if doc is not None:
        (top / "AGENTS.md").write_text(doc, encoding="utf-8")


def build_fixture_install(top):
    """A scratch repository: the loop kit's verbs stubbed, the roles kit's filler copied, a charter."""
    roles = launch.resolve_kit_dir("roles", "handoff.py", HERE)
    grammar = launch.resolve_kit_dir("memory-tree", "id_grammar.py", roles)   # the roles library's slug grammar
    tools = top / HERE.parent.name   # this install's own tool root and kit names, never a literal prefix
    loop = tools / launch.resolve_kit_dir("loop", "position.py", HERE).name
    subprocess.run(["git", "init", "-q", str(top)], check=True, capture_output=True, timeout=60)
    for kit in (loop, tools / HERE.name):
        kit.mkdir(parents=True)
    for name, text in FX_STUBS.items():
        (loop / name).write_text(text, encoding="utf-8")
    shutil.copytree(roles, tools / roles.name, ignore=shutil.ignore_patterns("__pycache__"))
    (tools / grammar.name).mkdir()
    shutil.copy2(grammar / "id_grammar.py", tools / grammar.name)
    (top / ".memory-tree.conf").write_text('MEMORY_ROOT=memory\nCHARTER="AGENTS.md"\n', encoding="utf-8")
    write_fixture_plant(top, position=build_fixture_position(1), declaration=FX_DECLARATION, listed="", doc=FX_DOC)
    return tools / HERE.name


def build_fixture_position(n, answer="act", reason=FX_REASON):
    nxt = {"item": "item.build.unit", "unit": f"TOOL-fx-{n}", "actor": "role:gov-builder",
           "key": f"item.build.unit@TOOL-fx-{n}#{n}"}
    return {"slug": FX, "answer": answer, "reason": reason, "next": nxt if answer == "act" else None}


def run_fixture_verb(here, top):
    """`python step.py fx` over the scratch install, in process -> (exit, stdout lines, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = print_step_line(FX, here, top)
    return rc, out.getvalue().splitlines(), err.getvalue()


def run_fixture_beats(here, top, values, restart_before=()):
    """One supervisor beat per entry of `values`, the attendance value planted before it, its launch a stub
    recording how many announce lines preceded it -> (the log's lines, the launches)."""
    launches, sup = [], None
    log = resolve_announce_log(FX, top)
    for i, value in enumerate(values, 1):
        if sup is None or i in restart_before:
            sup = supervise.Supervisor(top, FX, 1, here=here)
            sup.run_launch = lambda nxt: launches.append(
                (nxt["key"], len(log.read_text(encoding="utf-8").splitlines()) if log.is_file() else 0))
        write_fixture_plant(top, position=build_fixture_position(i), listed=FX_ANNOUNCE if value == "announce" else "")
        with contextlib.redirect_stdout(io.StringIO()):
            sup.run_position()
    lines = log.read_text(encoding="utf-8").splitlines() if log.is_file() else []
    return lines, launches


def run_step_plant(case):
    """One plant over its own scratch install -> the misses, empty when it held."""
    misses = []

    def check(ok, what):
        if not ok:
            misses.append(what)
    top = pathlib.Path(tempfile.mkdtemp(prefix="step-"))
    try:
        here = build_fixture_install(top)
        if case == "render":   # AC1, the reason's ` · ` included, and a declaration's own step read
            rc, out, err = run_fixture_verb(here, top)
            check(rc == 0 and out == [FX_LINE], f"render printed {out} {err.strip()}, exit {rc}")
            write_fixture_plant(top, position=build_fixture_position(1, reason="ready · now"),
                                declaration=dict(FX_DECLARATION, step="step.other"))
            rc, out, err = run_fixture_verb(here, top)
            check(rc == 0 and out == ["step — fx · step.other · item.build.unit · gov-builder · ready, now · "
                                      "writes product"], f"the second render printed {out} {err.strip()}")
        elif case == "no-shape":   # AC4
            write_fixture_plant(top, doc=FX_DOC.replace(FX_STEP_SHAPE, ""))
            rc, out, err = run_fixture_verb(here, top)
            check(rc == 2 and not out and "AGENTS.md" in err, f"no-shape printed {out} {err.strip()}, exit {rc}")
        elif case == "awaiting":   # AC5
            write_fixture_plant(top, position=build_fixture_position(1, "awaiting", "an owner decision"))
            rc, out, err = run_fixture_verb(here, top)
            check(rc == 0 and out == ["next — none · awaiting · an owner decision"],
                  f"awaiting printed {out} {err.strip()}, exit {rc}")
        elif case in ("announce", "unattended"):   # AC2
            lines, launches = run_fixture_beats(here, top, [case, case])
            owed = 2 if case == "announce" else 0
            check(len(lines) == owed and all(FX_LINE in ln and ln.endswith(" · attendance announce")
                                             for ln in lines), f"{case} logged {lines}")
            check([n for _k, n in launches] == ([1, 2] if owed else [0, 0]),
                  f"{case} launched after {launches} announce line(s)")
        elif case == "begins":   # AC3, a restart before the fourth beat
            lines, launches = run_fixture_beats(here, top, ["unattended", "announce", "announce", "announce"],
                                                restart_before=(4,))
            begun = [i for i, ln in enumerate(lines) if " · begins · " in ln]
            check(len(lines) == 3 and begun == [0], f"begins logged {lines}")
            check(len(launches) == 4, f"begins launched {launches}")
    except (LookupError, OSError, subprocess.SubprocessError) as exc:
        misses.append(f"unarmed · {exc}")
    finally:
        remove_tree(top)
    return misses


PLANTS = ("render", "no-shape", "awaiting", "announce", "unattended", "begins")


def run_fixture(plant=None) -> int:
    missed = 0
    for case in [plant] if plant else PLANTS:
        misses = run_step_plant(case)
        print(f"{SAY}: fixture · {case} · {'held' if not misses else 'MISSED ' + '; '.join(misses)}", flush=True)
        missed += bool(misses)
    return 1 if missed else 0


def main(argv) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    if argv[:1] == ["--fixture"]:
        if argv[1:] and (len(argv) != 3 or argv[1] != "--plant" or argv[2] not in PLANTS):
            print(f"usage: python step.py --fixture [--plant {'|'.join(PLANTS)}]", file=sys.stderr)
            return 2
        return run_fixture(argv[2] if argv[1:] else None)
    if len(argv) != 1 or not SLUG_RE.fullmatch(argv[0]):
        print("usage: python step.py <slug> | --fixture [--plant <case>]", file=sys.stderr)
        return 2
    rc, top = supervise.run_git(os.getcwd(), "rev-parse", "--show-toplevel")
    return print_step_line(argv[0], HERE, top if not rc and top else os.getcwd())


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
