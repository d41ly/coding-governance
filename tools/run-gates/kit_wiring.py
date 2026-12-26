#!/usr/bin/env python3
"""kit_wiring.py — the one wiring verdict: every installed kit's own `[check]`, run (DEPL-dShippedRelease-10).

    python <prefix>/run-gates/kit_wiring.py                  # every descriptor's check: the leg
    python <prefix>/run-gates/kit_wiring.py --kits <id>,...  # those kits alone, one absent here announced

Each kit declares in its descriptor's `[check]` table the argv that proves its own install still matches
what it renders, or `none` and why it has nothing to prove. This verb reads every tracked `kit.toml` one
directory below the tool root through `regen.read_descriptors`, resolves each argv through
`regen.resolve_argv`, runs them as regen runs a check, a few at once, and prints one line per kit. A kit
whose check fails prints the last lines of its output under its line, so a red names the kit to look at.

GOV'S OWN ROW. A `[check.gov]` table's argv replaces the kit's where the tree holds govkit, read as regen
reads an `exists:` test, so gov's own run can differ and an adopter's tree never reads it.

EXIT 0 every check passed · 1 a check failed, timed out or could not be resolved · 2 REFUSED: a descriptor
that does not parse, no descriptor declaring a check, an unknown flag, or no usable bash.

WHAT IT DOES NOT CHECK. A kit declaring `none`, counted on the last line. A flat entry, whose descriptor
sits in no kit directory: each declares `none`. And whether a kit's check asks enough: it is the kit's own.
"""
import os
import pathlib
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(os.path.abspath(__file__)).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import regen  # noqa: E402 - this kit's own descriptor reader, token resolver and bounded runner

SAY = "kit-wiring"
#: where a `[check.gov]` row is read: the test regen's own gov-only row carries
GOV_WHEN = "exists:{prefix}/govkit/govkit.py"


def read_check_rows(root, tool_rel, kits=None):
    """([{kit, where, argv, why}], silent): one row per descriptor of the tree at `root` whose `[check]` declares
    an argv, gov's own argv in its place where `[check.gov]` holds one and govkit sits in the tree, and the ids of
    those declaring none. `argv` is None and `why` says what, where the argv does not resolve or names a script the
    tree lacks. `kits` keeps those ids alone."""
    tokens, rows, silent = regen.read_token_values(root, tool_rel), [], []
    for kit_rel, desc in regen.read_descriptors(root, tool_rel):
        kit = str(desc.get("id") or pathlib.Path(kit_rel).name)
        if kits is not None and kit not in kits:
            continue
        where, ctx = f"{kit_rel}/kit.toml [check]", {"kit": kit_rel, **tokens}
        check = desc.get("check") if isinstance(desc.get("check"), dict) else {}
        gov = check.get("gov")
        if isinstance(gov, dict) and regen.check_when(root, GOV_WHEN, ctx, where):
            check, where = gov, f"{kit_rel}/kit.toml [check.gov]"
        if "argv" not in check:
            silent.append(kit)
            continue
        row = {"kit": kit, "where": where, "argv": None, "why": ""}
        try:
            row["argv"] = regen.check_operand(regen.resolve_argv(check["argv"], ctx, where), root, where)
        except regen.Refusal as exc:
            row["why"] = str(exc)
        rows.append(row)
    return rows, silent


def run_check_rows(root, rows, bound):
    """Run every row's argv, `regen.DEFAULT_JOBS` at once: -> (lines, red), one line per row in descriptor order
    and, under a red one, the end of its output."""
    def run_row(row):
        return regen.run_command(row["argv"], root, bound) if row["argv"] else (None, "", 0)
    with ThreadPoolExecutor(max_workers=regen.DEFAULT_JOBS) as pool:
        results = list(pool.map(run_row, rows))
    lines, red = [], 0
    for row, (status, out, secs) in zip(rows, results):
        if status == 0:
            lines.append(f"{SAY}: ok   {row['kit']} · {secs}s")
            continue
        red += 1
        if row["argv"] is None:
            lines.append(f"{SAY}: RED  {row['kit']} · not run · {row['why']}")
            continue
        said = "timed out" if status == "TIMEOUT" else f"exit {status}"
        lines.append(f"{SAY}: RED  {row['kit']} · {said} · {row['where']}: {regen.render_argv(row['argv'])} · {secs}s")
        lines += [f"{SAY}:     | {ln}" for ln in [x for x in out.splitlines() if x.strip()][-regen.TAIL_LINES:]]
    return lines, red


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
    kits = None
    if len(argv) == 2 and argv[0] == "--kits" and all(argv[1].split(",")):
        kits = argv[1].split(",")
    elif argv:
        print(f"usage: {pathlib.Path(__file__).name} [--kits <id>,<id>]", file=sys.stderr)
        return 2
    try:
        tool_rel = pathlib.Path(os.path.relpath(HERE.parent, regen.derive_repo_root(HERE))).as_posix()  # gov:one-root — a walk up from the kit directory
        tool_rel = "" if tool_rel == "." else tool_rel
        root = regen.read_toplevel()
        rows, silent = read_check_rows(root, tool_rel, kits)
        bound = regen.read_knob("GATE_REGEN_BOUND", regen.DEFAULT_BOUND)
        if kits is not None:
            for kit in kits:
                if kit not in {r["kit"] for r in rows}:
                    print(f"{SAY}: {kit} · {'declares no check' if kit in silent else 'not installed here'}, nothing run")
        elif not rows:
            raise regen.Refusal("no kit descriptor of this tree declares a [check] argv, so nothing was asked")
        if any(r["argv"] and r["argv"][0] == "bash" for r in rows):
            regen.BASH = regen.resolve_bash(HERE / "regen.py")
            if not regen.BASH:
                raise regen.Refusal("a check runs bash and no bash resolved that can see this tree; set GOV_BASH "
                                    "to Git's bash")
    except regen.Refusal as exc:
        print(f"{SAY}: REFUSED — {exc}")
        return 2
    lines, red = run_check_rows(root, rows, bound)
    print("\n".join([*lines, f"{SAY}: {len(rows)} check(s) run · {red} red · {len(silent)} kit(s) declare none"]))
    return 1 if red else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
