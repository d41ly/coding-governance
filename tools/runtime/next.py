#!/usr/bin/env python3
"""next.py — what now: the loop kit's position engine asked, its answer ending in one `next —` line
(TOOL-dWellOiledMachine-2).

    python next.py <slug> [--json]                     the engine's lines, the `next —` line last
    python next.py --tail [<slug>]                     that last line alone, for a command to end with
    python next.py --fixture --plant <case> [--tail]   the engine's plant, rendered the same way
    python next.py --check-commands [--derive|--write] every declared command ends with the tail

THE VERB runs `<loop kit>/position.py <slug>` as a bounded subprocess, the loop kit found through the
inlined `resolve_kit_dir` this kit's `launch` carries, since a kit imports no sibling kit. It prints the
engine's lines in the engine's order. Under the answer `act` the engine's own `next — <item tag> · unit
<unit> · actor <actor> · key <instance key>` line moves last; under any other answer the terminal
`next — none · <answer> · <reason>` takes its place, last. `--json` prints the engine's object with one
field more, `next_line`, holding that last line. Exit 0 for every answer but `invalid-input`, 2.
`--tail` with no slug reads `GOV_BUILD`; with neither it prints `next — none · unbound · no build named`
and exits 0.

THE CHECK reads every `[[command]]` row of the tracked `<tool root>/*kit.toml`, the population the loop
kit's `check-commands` reads. A row is a laggard unless it carries `terminal = true`, its `run` file
spells a call to the tail (`next.py --tail`, or the runtime kit's `next.py` through `resolve_kit_dir`),
or its `run` file is this one. Each laggard is named `command.<id>.<verb>`. `--derive` prints one
`<name> TAB 1` row per laggard, the seed of the `next-laggards` ledger. The plain check, and `--write`,
hand those rows to the policy kit's `lists --check|--write next-laggards --derived <file>` and exit as
it does: 1 a laggard the list lacks, a listed name no longer a laggard, or one above the base; 2 a
refusal. A population of no row prints `unarmed` and exits 0, never green.

WHAT IT DOES NOT CHECK: whether the tail is a command's LAST line on every path. The check reads the
`run` file, never a run of it, so an early `exit` before the call passes; each command's own suite owns
its exit paths.
"""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import tomllib

HERE = pathlib.Path(os.path.abspath(__file__)).parent
sys.path.insert(0, str(HERE))
import launch  # noqa: E402  (its inline resolve_kit_dir; a kit imports no sibling kit)

SAY = "next"
ENGINE_TIMEOUT = 600
POPULATION = "next-laggards"
UNBOUND = "next — none · unbound · no build named"
POSITION_RE = re.compile(r"position — .* · answer (\S+) · (.*)")
# A call to the tail: `next.py --tail` with at most a quote, bracket or comma between, or the runtime
# kit's `next.py` found through `resolve_kit_dir`.
TAIL_RE = re.compile(r"next\.py\W{0,6}--tail|resolve_kit_dir\(\s*[\"']runtime[\"']\s*,\s*[\"']next\.py[\"']")


def render_terminal_line(answer, reason):
    """The terminal form, `next — none · <answer> · <reason>`."""
    return "next — none · %s · %s" % (answer, reason)


def render_act_line(item):
    """The engine's `act` line from its JSON `next` item, for `--json` alone: the line output carries the
    engine's own line, and this is its shape, `<prefix>/loop/position.py#render_position_lines`."""
    return "next — %s · unit %s · actor %s · key %s" % (item["item"], item["unit"], item["actor"], item["key"])


def run_engine(argv):
    """-> (exit, stdout, stderr) of `<loop kit>/position.py <argv>`; exit None where it did not run."""
    try:
        engine = launch.resolve_kit_dir("loop", "position.py", HERE) / "position.py"
        p = subprocess.run([sys.executable, str(engine), *argv], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=ENGINE_TIMEOUT)
    except LookupError as exc:
        return None, "", str(exc)
    except subprocess.TimeoutExpired:
        return None, "", "the engine ran past %ds" % ENGINE_TIMEOUT
    return p.returncode, p.stdout.replace("\r", ""), p.stderr


def derive_next_lines(lines):
    """-> (the engine's lines, its `next —` line moved last under `act` or replaced by the terminal
    line under any other answer, the answer)."""
    m = next((POSITION_RE.fullmatch(ln) for ln in lines if ln.startswith("position — ")), None)
    answer, reason = m.groups() if m else ("invalid-input", "the engine printed no position line")
    item = [ln for ln in lines if ln.startswith("next — ")]
    rest = [ln for ln in lines if not ln.startswith("next — ")]
    return rest + [item[0] if answer == "act" and item else render_terminal_line(answer, reason)], answer


def print_next(argv, tail, fixture):
    """The verb, `--tail` and `--fixture`: the engine run over `argv`, its lines or the last alone."""
    rc, out, err = run_engine(argv)
    sys.stderr.write(err)
    lines = out.splitlines()
    if fixture:  # the plant's engine lines sit above its `next:` line
        cut = next((i for i, ln in enumerate(lines) if ln.startswith("next: ")), len(lines))
        lines = lines[:cut]
    shown, answer = derive_next_lines(lines if rc is not None else [])
    for line in shown[-1:] if tail else shown:
        print(line)
    return 2 if answer == "invalid-input" else 0


def print_next_json(slug):
    """`--json`: the engine's object with `next_line`, the last line the verb prints."""
    rc, out, err = run_engine([slug, "--json"])
    sys.stderr.write(err)
    try:
        obj = json.loads(out) if rc is not None else None
    except ValueError:
        obj = None
    if not isinstance(obj, dict):
        obj = {"next_line": render_terminal_line("invalid-input", "the engine printed no JSON object")}
        print(json.dumps(obj, ensure_ascii=False))
        return 2
    answer, item = obj.get("answer"), obj.get("next")
    obj["next_line"] = (render_act_line(item) if answer == "act" and item
                        else render_terminal_line(answer, obj.get("reason")))
    print(json.dumps(obj, ensure_ascii=False))
    return 2 if answer == "invalid-input" else 0


def derive_laggards(top, kit_rel):
    """-> (rows, terminal rows, the sorted laggard names) over every `[[command]]` row of the tracked
    `<tool root>/*kit.toml`, the tool root the parent of this kit's directory `kit_rel`. A descriptor that
    does not read is skipped: the loop kit's `check-commands` reds it."""
    troot = pathlib.PurePosixPath(kit_rel).parent.as_posix()
    spec = "*kit.toml" if troot == "." else troot + "/*kit.toml"
    p = subprocess.run(["git", "ls-files", "--", spec], cwd=top, capture_output=True, text=True,
                       encoding="utf-8", timeout=60)
    me = os.path.normcase(os.path.abspath(__file__))
    rows = terminal = 0
    laggards = []
    for rel in p.stdout.splitlines():
        try:
            data = tomllib.loads((top / rel).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
            continue
        for row in data.get("command") or []:
            rows += 1
            if row.get("terminal") is True:
                terminal += 1
                continue
            run = row.get("run")
            path = (top / rel).parent / run if isinstance(run, str) and run else None
            if path is not None and os.path.normcase(os.path.abspath(path)) == me:
                continue  # this kit's own `next` row: its run file is the tail
            try:
                text = path.read_text(encoding="utf-8", errors="replace") if path else ""
            except OSError:
                text = ""
            if not TAIL_RE.search(text):
                laggards.append("command.%s.%s" % (data.get("id"), row.get("verb")))
    return rows, terminal, sorted(laggards)


def run_check_commands(mode):
    """`--check-commands`, with `--derive` or `--write`: the population graded against `next-laggards`."""
    p = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=60)
    top = pathlib.Path(p.stdout.strip()) if p.returncode == 0 and p.stdout.strip() else None
    kit_rel = os.path.relpath(HERE, top) if top else os.pardir
    if top is None or kit_rel.split(os.sep)[0] == os.pardir:
        print("%s: refused · this kit sits in no repository at the working directory" % SAY, file=sys.stderr)
        return 2
    rows, terminal, laggards = derive_laggards(top, pathlib.Path(kit_rel).as_posix())
    derived = "".join("%s\t1\n" % n for n in laggards)
    if mode == "--derive":
        sys.stdout.write(derived)
        return 0
    print("%s: check-commands · %d command(s) · %d terminal · %d laggard(s)" % (SAY, rows, terminal, len(laggards)))
    for name in laggards:
        print("%s: laggard · %s · its run spells no `next.py --tail` and its row no `terminal = true`" % (SAY, name))
    if not rows:
        print("%s: check-commands · unarmed · no [[command]] row, so nothing is graded" % SAY)
        return 0
    try:
        policy = launch.resolve_kit_dir("policy", "policy.py", HERE) / "policy.py"
    except LookupError as exc:
        print("%s: refused · %s" % (SAY, exc), file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix="next-") as d:
        path = pathlib.Path(d, "derived.txt")
        path.write_text(derived, encoding="utf-8", newline="\n")
        p = subprocess.run([sys.executable, str(policy), "lists", "--write" if mode == "--write" else "--check",
                            POPULATION, "--derived", str(path)], cwd=top, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=ENGINE_TIMEOUT)
    sys.stdout.write(p.stdout)
    sys.stderr.write(p.stderr)
    return p.returncode


def main(argv):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", newline="\n")
    ap = argparse.ArgumentParser(prog="next.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("slug", nargs="?")
    ap.add_argument("--json", action="store_true", help="the engine's object with next_line")
    ap.add_argument("--tail", action="store_true", help="the last line alone")
    ap.add_argument("--fixture", action="store_true", help="the engine's plant")
    ap.add_argument("--plant", metavar="CASE")
    ap.add_argument("--check-commands", action="store_true", help="every declared command ends with the tail")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--derive", action="store_const", const="--derive", dest="mode")
    mode.add_argument("--write", action="store_const", const="--write", dest="mode")
    args = ap.parse_args(argv)
    if args.check_commands:
        if args.slug or args.json or args.tail or args.fixture or args.plant:
            ap.error("--check-commands takes --derive or --write and nothing else")
        return run_check_commands(args.mode)
    if args.mode:
        ap.error("--derive and --write are flags of --check-commands")
    if args.fixture != bool(args.plant) or (args.fixture and (args.slug or args.json)):
        ap.error("--fixture takes --plant <case>, --tail and nothing else")
    if args.fixture:
        return print_next(["--fixture", "--plant", args.plant], args.tail, True)
    if args.json and args.tail:
        ap.error("--json and --tail are two outputs; ask one")
    slug = args.slug or (os.environ.get("GOV_BUILD") if args.tail else None)
    if not slug:
        if args.tail:
            print(UNBOUND)
            return 0
        ap.error("a slug, or --tail, --fixture --plant <case> or --check-commands")
    return print_next_json(slug) if args.json else print_next([slug], args.tail, False)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
