#!/usr/bin/env python3
"""retire_reuse_lookup.py — the upgrade step `codebase-map/retire-reuse-lookup` (TOOL-dLinkedLibrary-3, S6).

    python <prefix>/govkit/steps/retire_reuse_lookup.py up|down|witness <target>

Its row is the codebase-map descriptor's `[[upgrade]]`, beside the registry's `[[retired]]` row
`codebase-map/reuse-lookup`. The UP takes the behaviour-to-seam lookup `reuse_lookup.py` and its agent
file `reuse-lookup.agent.md` out of the target's codebase-map kit directory, and re-points the last
`.unattended.conf` `MAP_CLI` assignment as bash reads it, where its value names `reuse_lookup.py`, at
`house_index.py` beside it in place on that line, every other byte of the conf kept
(TOOL-dLinkedLibrary-70 S2). Its before-image is written first through
`upgrade_steps.write_before_image`. The DOWN restores each path from that image through
`upgrade_steps.write_from_before_image`. The WITNESS reads `MAP_CLI` as the last assignment bash
leaves set, each conf line read by bash's word rule through `govkit.parse_conf_assignment`
(TOOL-dLinkedLibrary-69 S2). It exits 0 when both files are absent, that `MAP_CLI` names no lookup,
and, where it names `house_index.py`, it names a file under the target through
`upgrade_steps.check_contained`, which is the step applied; it prints a value that names no file.
A blank `MAP_CLI`, one naming any other file, and a target with no conf add no condition.

THE KIT DIRECTORY is read, never guessed: the directory of a `MAP_CLI` naming the lookup, and the one
`upgrade_steps.resolve_kit_dir` answers for the kit's `map_lib.py` in the target (its receipt row, else
the root probe). A target holding neither file and no `MAP_CLI` naming the lookup, gov's own tree once
its pass has retired them, is an up that exits 0 writing nothing.

Exit 0 done, 1 refused naming the path (nothing written), 2 a usage error.
WHAT IT DOES NOT CHECK: that a `MAP_CLI` naming any file but `house_index.py` names a file, nor the
value the before-image recorded.
"""

import importlib.util
import pathlib
import posixpath
import sys

STEP_ID = "codebase-map/retire-reuse-lookup"
FILES = ("reuse_lookup.py", "reuse-lookup.agent.md")
LOOKUP, HOUSE_INDEX = "reuse_lookup.py", "house_index.py"
CONF = ".unattended.conf"


def load_steps():
    """The step reader beside this file's directory, imported by its path: the runner's `-I` drops
    this file's own directory from `sys.path`, and the before-image helpers live there."""
    path = pathlib.Path(__file__).resolve().parents[1] / "upgrade_steps.py"
    mod = sys.modules.get("upgrade_steps")
    if mod is not None and getattr(mod, "__file__", None) and pathlib.Path(mod.__file__).resolve() == path:
        return mod
    spec = importlib.util.spec_from_file_location("upgrade_steps", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["upgrade_steps"] = mod
    spec.loader.exec_module(mod)
    return mod


STEPS = load_steps()
Refusal = STEPS.Refusal


def read_map_cli_line(text: str) -> tuple[int, str] | None:
    """The `(index, value)` of the last line of `text.splitlines(keepends=True)` whose
    `govkit.parse_conf_assignment` key is `MAP_CLI`, each line parsed without its line end, else None
    (TOOL-dLinkedLibrary-70 S2): the one walk of the last assignment, which `read_map_cli` and
    `render_conf` both read (F3). Line 1 is parsed with any BOM it opens with, so a BOM-led first-line
    assignment assigns nothing, as bash assigns nothing and as `inherited_red.py` reads such a line,
    and a BOM-led lookup value is neither witnessed nor re-pointed (TOOL-dLinkedLibrary-80 S19)."""
    parse = STEPS.load_govkit().parse_conf_assignment
    found = None
    for i, ln in enumerate(text.splitlines(keepends=True)):
        kv = parse((ln.splitlines() or [""])[0])
        if kv and kv[0] == "MAP_CLI":
            found = (i, kv[1])
    return found


def read_map_cli(text: str) -> str | None:
    """The `MAP_CLI` value bash leaves set after sourcing the conf text: `read_map_cli_line`'s value,
    else None (TOOL-dLinkedLibrary-69 S1)."""
    found = read_map_cli_line(text)
    return found[1] if found else None


def read_lookup_clis(data: bytes | None, name: str = LOOKUP) -> list[str]:
    """The one `MAP_CLI` value `read_map_cli` reads from the conf's bytes, decoded as UTF-8 with
    `errors="replace"`, as a one-item list where its last path segment is `name`, the lookup by
    default, else []."""
    value = read_map_cli((data or b"").decode("utf-8", "replace"))
    return [value] if value is not None and value.replace("\\", "/").split("/")[-1] == name else []


def render_conf(data: bytes) -> bytes:
    """The conf's bytes with the value of the line `read_map_cli_line` names, where `read_lookup_clis`
    finds it naming the lookup, ending `house_index.py` instead: the value is its first occurrence
    after the line's `=`, and every other byte, that line's indentation, `export`, quotes, comment and
    line end among them, is kept through `surrogateescape` (TOOL-dLinkedLibrary-70 S2). The bytes it
    was given where the last assignment names no lookup."""
    if not read_lookup_clis(data):
        return data
    text = data.decode("utf-8", "surrogateescape")
    lines = text.splitlines(keepends=True)
    i, value = read_map_cli_line(text)
    ln = lines[i]
    at = ln.index(value, ln.index("=") + 1)
    lines[i] = ln[:at] + value[:-len(LOOKUP)] + HOUSE_INDEX + ln[at + len(value):]
    return "".join(lines).encode("utf-8", "surrogateescape")


def derive_kit_dirs(target: pathlib.Path, conf: bytes | None) -> list[str]:
    """The target-relative directories that may hold the two files: each `MAP_CLI` lookup's
    directory inside the target, and the one holding the kit's `map_lib.py` where it resolves."""
    heads = [posixpath.dirname(v.replace("\\", "/")) for v in read_lookup_clis(conf)]
    dirs = [STEPS.derive_contained_rel(h) if h else "." for h in heads]
    try:
        found = STEPS.resolve_kit_dir("codebase-map", "map_lib.py", target)
        dirs.append(found.relative_to(target).as_posix())
    except (LookupError, ValueError):
        pass
    return list(dict.fromkeys(d for d in dirs if d is not None))


def derive_paths(target: pathlib.Path) -> list[str]:
    """Every path the up writes or removes, as it stands now: each of the two files present in a
    kit directory, then the conf where a `MAP_CLI` names the lookup. [] is the step applied."""
    conf = target / CONF
    data = conf.read_bytes() if conf.is_file() else None
    rels = [f"{d}/{f}".removeprefix("./") for d in derive_kit_dirs(target, data) for f in FILES]
    held = [r for r in rels if STEPS.check_contained(target, r).is_file()]
    return held + ([CONF] if read_lookup_clis(data) else [])


def cmd_up(target: pathlib.Path) -> int:
    """Retire the two files and re-point a lookup `MAP_CLI`, after writing their before-image; write
    nothing where neither file is held and no `MAP_CLI` names the lookup."""
    paths = derive_paths(target)
    if not paths:
        print(f"retire-reuse-lookup: up · no {' or '.join(FILES)} and no MAP_CLI naming the lookup at "
              f"{target.as_posix()}, so there is nothing to retire")
        return 0

    def derive_after(before):
        """The bytes each path takes after `up`: None for a removed file, the re-pointed conf."""
        if before is None:  # the first up: the conf's bytes now; a removed file's need none
            before = {r: (target / CONF).read_bytes() if r == CONF else None for r in paths}
        return {r: render_conf(data) if r == CONF else None for r, data in before.items()}

    after = STEPS.write_before_image(target, STEP_ID, derive_after)
    for rel, data in after.items():
        dest = STEPS.check_contained(target, rel)
        if data is None:
            dest.unlink(missing_ok=True)
        else:
            dest.write_bytes(data)
    print(f"retire-reuse-lookup: up · {', '.join(sorted(after))} retired or re-pointed at {HOUSE_INDEX}")
    return 0


def cmd_down(target: pathlib.Path) -> int:
    """Restore every path `up` changed from its before-image, byte for byte."""
    restored = STEPS.write_from_before_image(target, STEP_ID)
    print(f"retire-reuse-lookup: down · restored {', '.join(restored) or 'nothing: no before-image, no up applied'}")
    return 0


def cmd_witness(target: pathlib.Path) -> int:
    """Exit 0 when neither file is held, the last `MAP_CLI` assignment names no lookup and, where it
    names `house_index.py`, names a file under the target (TOOL-dLinkedLibrary-42 S2,
    TOOL-dLinkedLibrary-69 S2), naming each path or value left."""
    left = derive_paths(target)
    for rel in left:
        print(f"retire-reuse-lookup: witness · {rel} " + ("names the lookup in MAP_CLI" if rel == CONF else "is present")
              + ": not applied")
    conf = target / CONF
    data = conf.read_bytes() if conf.is_file() else None
    dangling = [v for v in read_lookup_clis(data, HOUSE_INDEX) if not STEPS.check_contained(target, v).is_file()]
    for value in dangling:
        print(f"retire-reuse-lookup: witness · MAP_CLI={value} names no file under the target: not applied")
    if not left and not dangling:
        print("retire-reuse-lookup: witness · no lookup file, no MAP_CLI naming it, and every MAP_CLI naming "
              f"{HOUSE_INDEX} names a file: applied")
    return 1 if left or dangling else 0


def main(argv: list[str]) -> int:
    """Run the named phase over the target, exiting 2 on a bad argv and 1 on a refusal."""
    verbs = {"up": cmd_up, "down": cmd_down, "witness": cmd_witness}
    if len(argv) != 2 or argv[0] not in verbs:
        sys.stderr.write("usage: python retire_reuse_lookup.py up|down|witness <target>\n")
        return 2
    try:
        return verbs[argv[0]](pathlib.Path(argv[1]).resolve())
    except (Refusal, OSError) as e:
        sys.stderr.write(f"retire-reuse-lookup: {argv[0]} refused · {e}\n")
        return 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main(sys.argv[1:]))
