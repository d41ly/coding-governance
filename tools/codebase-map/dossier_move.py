"""dossier_move — a dossier's header stays as the feature node; its prose moves out (codebase-map kit).

Run from the adopting repo's root (`<kit>` is this kit's install prefix):

    python <kit>/dossier_move.py plan --build <slug> --unit <id>   # what would move, what is left to propose
    python <kit>/dossier_move.py apply --build <slug> --unit <id>  # the move, then one `propose` per seam
    python <kit>/dossier_move.py --fixture [--plant <case>]        # a throwaway map, its case, PASS or FAIL

TOOL-dLinkedLibrary-19 S3, its build and unit the caller's (TOOL-dLinkedLibrary-50). A dossier under
`<MAP_ROOT>/features/` keeps its H1, its toml fence, one `Prose: <record>` line and the block
`## Reuse affordance` keeps: the heading, then its `seam` and `none` paragraphs
(`map_lib.py#read_affordance_paragraphs`) with the line breaks between them. Everything else moves, byte
for byte, into one record per feature, `<MEMORY_ROOT>/builds/<slug>/build/<date>-build-<id>-dossier-<feature>.md`,
`MEMORY_ROOT` the memory-tree kit's `.memory-tree.conf` key: the prose before the first section, then every
`## ` section in dossier order, the affordance section's place taken, where it holds a `prose` paragraph,
by a `## Reuse affordance` section of those paragraphs. A dossier already holding its `Prose:` line moves
nothing; a dossier with no prose writes nothing.

Each seam paragraph is proposed as a reuse entry through the memory-tree kit's `reuse_entries.py propose`,
`--name <feature>-<n>`, `<n>` its place among its section's seams, skipped where its proposal record
exists. A seam whose directive passes the `block` budget of the playbook kit's
`instruction_units.py#BUDGET_BYTES`, or whose `propose` exits non-zero, is listed `not proposed` with its
length or `propose`'s last line, and stays in the kept block, so a later `apply` files exactly what is left.

`plan` prints each part still to move and each seam with no proposal record as `to propose`, and writes
nothing. `apply` prints every path it wrote and every seam it did not propose.

Before any path join, either verb checks `--build` against the slug grammar's `BUILD_SLUG_RE` and `--unit`
against `parse_id_parts`, both the memory-tree kit's `id_grammar.py` read at call time through
`map_lib.py#resolve_kit_dir` (TOOL-dLinkedLibrary-64 S14), so a value holding `..` or a separator names no
path. WHAT IT DOES NOT DO: it does not check the moved prose is true or still cited, and it does not re-read a
dossier's header (the gate does).

Exit: `plan` 0; `apply` 0 where each `not proposed` line is an over-budget length or a refusal naming the
reuse-part ask, 1 after its writes where any other refusal is listed; either verb 2, before any write,
when `--build` or `--unit` is missing or outside the grammar, the memory-tree kit does not resolve, a
dossier does not parse, or `<MEMORY_ROOT>/builds/<slug>/` is no folder; `--fixture` 0 PASS, 1 FAIL, 2 an
unknown plant.
"""
from __future__ import annotations

import argparse
import ast
import contextlib
import datetime
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

KIT_DIR = Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))

import map_lib as m  # noqa: E402
import research_returns  # noqa: E402  memory-tree's, on the path map_lib's import appends: the conf reader
from reuse_entries import ASK_F1  # noqa: E402  memory-tree's: the refusal `propose` prints while the ask is open

SAY = "dossier-move"
PLANTS = ("move", "ask-open", "seam-long", "none-affordance", "twice", "prose-back", "missing-argument",
          "other-slug", "bad-values")
SEAM_HEAD_RE = re.compile(r"^seam:\s*")


def read_block_budget() -> int:
    """The `block` budget of the playbook kit's `instruction_units.py#BUDGET_BYTES`, read from its source,
    since a kit imports no sibling it does not require."""
    src = m.resolve_kit_dir("playbook", "instruction_units.py", KIT_DIR) / "instruction_units.py"
    for node in ast.parse(src.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "BUDGET_BYTES" for t in node.targets):
            return ast.literal_eval(node.value)["block"]
    raise LookupError(f"{src.as_posix()} declares no BUDGET_BYTES")


def derive_seam_text(lines) -> str:
    """A seam paragraph's lines, each stripped, joined by one space, less its leading `seam:`."""
    return SEAM_HEAD_RE.sub("", " ".join(ln.strip() for ln in lines), count=1)


def derive_need_phrase(seam: str) -> str:
    """The seam text after its first ` — ` up to the first `;` after it, or the whole text with no ` — `."""
    return seam.split(" — ", 1)[1].split(";", 1)[0].strip() if " — " in seam else seam.strip()


def read_dossiers(root: Path, ids, id_re) -> list[tuple[str, Path, str, str]]:
    """`(feature, path, LF text, line ending)` per dossier, every one parsed first so a header that does not
    parse refuses before any write (MapError naming it)."""
    tree = m.load_map_tree(tuple(ids), root=root, decision_id_re=id_re)
    out = []
    for d in tree.dossiers:
        path = m.map_root(root) / "features" / f"{d.feature}.md"
        raw = path.read_bytes().decode("utf-8")
        out.append((d.feature, path, raw.replace("\r\n", "\n"), "\r\n" if "\r\n" in raw else "\n"))
    return out


def derive_move(feature: str, dossier_rel: str, record_rel: str, text: str, unit: str):
    """`(a label per moved part, the record's text or None, the kept dossier's text or None)`; both None where
    the dossier holds its `Prose:` line or no prose. `text` has passed `parse_dossier`, so its fence is there."""
    lines = text.split("\n")
    close = text.count("\n", 0, m._TOML_FENCE_RE.search(text).end())
    heads = [k for k in range(close + 1, len(lines)) if lines[k].startswith("## ")]
    first = heads[0] if heads else len(lines)
    pre = [k for k in range(close + 1, first) if lines[k].strip()]
    if any(lines[k].startswith("Prose: ") for k in pre):
        return [], None, None
    head, runs = m._read_affordance_runs(lines)
    labels, parts = [], []
    if pre:
        labels.append("the prose before the first section")
        parts.append("\n".join(lines[pre[0]:pre[-1] + 1]))
    for a, nxt in zip(heads, heads[1:] + [len(lines)]):
        if a == head:
            prose = [(x, y) for kind, x, y in runs if kind == "prose"]
            if prose:
                labels += [f"{lines[a]} · prose paragraph at line {x + 1}" for x, _y in prose]
                parts.append("\n\n".join([lines[a], *("\n".join(lines[x:y]) for x, y in prose)]))
            continue
        b = max(k for k in range(a, nxt) if lines[k].strip()) + 1
        labels.append(lines[a])
        parts.append("\n".join(lines[a:b]))
    if not parts:
        return [], None, None
    record = (f"# {feature} — the dossier's prose, moved from {dossier_rel}\n\n**Serves:** research {unit}\n"
              f"**Caused-by:** {unit}\n\n"
              + "\n\n".join(parts) + "\n")
    kept = lines[:close + 1] + ["", f"Prose: {record_rel}"]
    if head is not None:
        block, prev = [lines[head]], head + 1
        for kind, a, b in runs:
            if kind != "prose":
                block += lines[prev:a] + lines[a:b]
            prev = b
        kept += [""] + block
    return labels, record, "\n".join(kept) + "\n"


def read_seams(feature: str, text: str, build_dir: Path, unit: str) -> list[tuple[str, str, bool]]:
    """`(name, seam text, proposal record exists)` per seam paragraph, `<feature>-<n>` in section order."""
    seams = [derive_seam_text(ln) for kind, ln in m.read_affordance_paragraphs(text) if kind == "seam"]
    return [(f"{feature}-{n}", s, any(build_dir.glob(f"*-build-{unit}-reuse-proposal-{feature}-{n}.md")))
            for n, s in enumerate(seams, 1)]


def check_build_unit(root: Path, build: str, unit: str) -> None:
    """LookupError naming the value where `--build` is no slug the grammar's `BUILD_SLUG_RE` fullmatches or
    `--unit` no id `parse_id_parts` reads, both of `root`, or naming the kit where the memory-tree kit's
    `id_grammar.py` does not resolve: read at call time, as `branch_reconcile.py#load_slug_grammar` reads it,
    so no sibling kit is imported at load (TOOL-dLinkedLibrary-64 S14, its section 8 F3)."""
    try:
        kit = m.resolve_kit_dir("memory-tree", "id_grammar.py", KIT_DIR)
    except LookupError as exc:
        raise LookupError(f"the memory-tree kit's id_grammar.py does not resolve, so --build and --unit go "
                          f"unchecked: {exc}") from None
    if str(kit) not in sys.path:
        sys.path.append(str(kit))
    import id_grammar  # noqa: PLC0415 — the sibling kit, reached through the resolver above
    try:
        if not id_grammar.derive_slug_grammar(root).BUILD_SLUG_RE.fullmatch(build):
            raise LookupError(f"--build {build!r} is no build slug under this tree's slug grammar")
        id_grammar.parse_id_parts(unit, root)
    except ValueError as exc:
        raise LookupError(f"--unit {unit!r}: {exc}") from None
    except id_grammar.ConfError as exc:
        raise LookupError(f"--build and --unit are read under the tree's id grammar, which did not read: "
                          f"{str(exc).splitlines()[0]}") from None


def check_build_folder(root: Path, build: str) -> Path:
    """`<MEMORY_ROOT>/builds/<build>`, the folder `reuse_entries.py#run_propose` checks for its own `--build`;
    LookupError naming it where it is no folder."""
    folder = root / research_returns.read_conf(root)["MEMORY_ROOT"] / "builds" / build
    if not folder.is_dir():
        raise LookupError(f"--build {build} names no build folder {folder.relative_to(root).as_posix()}")
    return folder


def derive_paths(root: Path, folder: Path, unit: str, feature: str, path: Path) -> tuple[Path, str, str]:
    """`(build dir, the dossier's repo path, the moved record's repo path)` under the build folder `folder`."""
    build_dir = folder / "build"
    today = datetime.date.today().isoformat()
    record = build_dir / f"{today}-build-{unit}-dossier-{feature}.md"
    return build_dir, path.relative_to(root).as_posix(), record.relative_to(root).as_posix()


def run_plan(root: Path, ids, id_re, build: str, unit: str) -> tuple[list[str], int]:
    """`plan`: each part still to move and each seam with no proposal record; writes nothing."""
    try:
        check_build_unit(root, build, unit)
        dossiers = read_dossiers(root, ids, id_re)
        folder = check_build_folder(root, build)
    except (m.MapError, LookupError) as exc:
        return [f"{SAY}: refused · {exc} · nothing written"], 2
    out = []
    for feature, path, text, _eol in dossiers:
        build_dir, dossier_rel, record_rel = derive_paths(root, folder, unit, feature, path)
        labels, _r, _d = derive_move(feature, dossier_rel, record_rel, text, unit)
        out += [f"move · {feature} · {label} → {record_rel}" for label in labels]
        out += [f"to propose · {name} · {seam[:72]}" for name, seam, filed
                in read_seams(feature, text, build_dir, unit) if not filed]
    return out + [f"{SAY}: plan · {sum(ln.startswith('move · ') for ln in out)} part(s) to move · "
                  f"{sum(ln.startswith('to propose · ') for ln in out)} seam(s) to propose"], 0


def run_propose_call(root: Path, tool: Path, feature: str, name: str, directive: str, need: str, build: str,
                     unit: str) -> tuple[int, str]:
    """`(exit, the last line printed)` of one `reuse_entries.py propose` call at `root`."""
    p = subprocess.run([sys.executable, str(tool), "propose", "--feature", feature, "--name", name,
                        "--text", directive, "--need", need, "--anchor", f"gov:feature feature.{feature}",
                        "--build", build, "--unit", unit], cwd=str(root), capture_output=True, text=True,
                       encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    said = [ln for ln in (p.stdout + p.stderr).splitlines() if ln.strip()]
    return p.returncode, said[-1] if said else f"propose exited {p.returncode} printing nothing"


def run_apply(root: Path, ids, id_re, build: str, unit: str, tool: Path | None = None) -> tuple[list[str], int]:
    """`apply`: every dossier's prose moved, then each seam with no proposal record proposed or listed."""
    try:
        check_build_unit(root, build, unit)
        dossiers = read_dossiers(root, ids, id_re)
        folder = check_build_folder(root, build)
        tool = tool or m.resolve_kit_dir("memory-tree", "reuse_entries.py", KIT_DIR) / "reuse_entries.py"
        budget = read_block_budget()
    except (m.MapError, LookupError) as exc:
        return [f"{SAY}: refused · {exc} · nothing written"], 2
    out, moved, proposed, listed, other = [], 0, 0, 0, False
    for k, (feature, path, text, eol) in enumerate(dossiers):
        build_dir, dossier_rel, record_rel = derive_paths(root, folder, unit, feature, path)
        _parts, record, kept = derive_move(feature, dossier_rel, record_rel, text, unit)
        if record is None:
            continue
        (root / record_rel).parent.mkdir(parents=True, exist_ok=True)
        (root / record_rel).write_bytes(record.replace("\n", eol).encode("utf-8"))
        path.write_bytes(kept.replace("\n", eol).encode("utf-8"))
        dossiers[k] = (feature, path, kept, eol)
        out += [f"wrote {record_rel}", f"wrote {dossier_rel}"]
        moved += 1
    # ponytail: one `propose` process per seam, in order; a pool if a tree's seams make it slow
    for feature, path, text, _eol in dossiers:
        build_dir = derive_paths(root, folder, unit, feature, path)[0]
        for name, seam, filed in read_seams(feature, text, build_dir, unit):
            if filed:
                continue
            directive = f"MUST reuse {seam}"
            size = len(directive.encode("utf-8"))
            if size > budget:
                out.append(f"not proposed · {name} · {size} bytes")
                listed += 1
                continue
            rc, last = run_propose_call(root, tool, feature, name, directive, derive_need_phrase(seam), build, unit)
            if rc == 0:
                out.append(f"proposed · {name} · {last}")
                proposed += 1
            else:
                out.append(f"not proposed · {name} · {last}")
                listed += 1
                other = other or ASK_F1 not in last
    return out + [f"{SAY}: apply · {moved} dossier(s) moved · {proposed} seam(s) proposed · {listed} listed"], (
        1 if other else 0)


# --------------------------------------------------------------------------------------------- the fixture

FIXTURE_IDS = ("flags",)
FIXTURE_BUILD, FIXTURE_UNIT = "tFixture", "TOOL-tFixture-1"
HEADER = """```toml
feature = "{f}"
title = "{t}"
status = "shipped"
streams = ["core"]
decisions = []

[claims]
flags = []

[paths]
globs = ["src/{f}/**"]
```"""
ALPHA_PRE = "Alpha's lead paragraph, the prose before its first section,\nwrapped over two lines."
ALPHA_SECTIONS = ("## Constraints & why\n\nAlpha keeps one constraint.",
                  "## Shared seams\n\nAlpha shares nothing.\n\n### A subsection\n\nStill alpha's.",
                  "## Gaps\n\nAlpha's one gap.")
SEAM_ONE = ("seam: alpha.one — reuse for the first need; extend via", "the first point, wrapped")
SEAM_TWO = "seam: alpha.two — reuse for the second need; extend via the second point"
#: the `seam-long` plant's second seam, its seam text 700 bytes: 24 before the run, 22 after it
LONG_SEAM = "alpha.two — reuse for " + "a" * 654 + "; extend via its point"
AFF_PROSE = "Alpha's affordance prose, a paragraph\nbetween its two seams."
NONE_LINE = "none — {f} is fixture glue, nothing to reuse"
STUB = '''import datetime, json, pathlib, sys
sys.stdout.reconfigure(encoding="utf-8")
here = pathlib.Path(__file__).parent
argv = sys.argv[1:]
name = argv[argv.index("--name") + 1]
if (here / "mode").read_text(encoding="utf-8").strip() != "admit":
    print("reuse-entry: refused · " + (here / "ask").read_text(encoding="utf-8") + " · nothing written")
    sys.exit(2)
with open(here / "calls.jsonl", "a", encoding="utf-8") as f:
    f.write(json.dumps(argv) + "\\n")
unit = argv[argv.index("--unit") + 1]
rec = pathlib.Path("memory", "builds", argv[argv.index("--build") + 1], "build",
                   datetime.date.today().isoformat() + "-build-" + unit + "-reuse-proposal-" + name + ".md")
rec.write_text("**Serves:** log " + unit + "\\n", encoding="utf-8")  # census: kept cause-writer fixture: the reuse-entry stub's placeholder record
print("reuse-entry: wrote " + rec.as_posix() + " · part " + name)
'''
GATE_RUN = '''import importlib.util, pathlib, sys
spec = importlib.util.spec_from_file_location("gate_over_fixture", sys.argv[1])
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)
gate.m.map_root = lambda root=None: pathlib.Path(sys.argv[2])
try:
    gate.test_dossier_holds_no_prose()
    print("ok   test_dossier_holds_no_prose")
except AssertionError as exc:
    print("FAIL test_dossier_holds_no_prose")
    print(exc)
'''


def render_alpha(plant) -> str:
    """The fixture dossier `alpha`: prose before its first section, three prose sections and an affordance
    section of a wrapped seam, a `prose` paragraph and a second seam, as the plant varies it."""
    two = "seam: " + LONG_SEAM if plant == "seam-long" else SEAM_TWO
    aff = NONE_LINE.format(f="alpha") if plant == "none-affordance" else "\n".join(
        [*SEAM_ONE, "", AFF_PROSE, two])
    return ("# alpha — the first fixture feature\n\n" + HEADER.format(f="alpha", t="Alpha — the first fixture")
            + "\n\n" + ALPHA_PRE + "\n\n" + ALPHA_SECTIONS[0] + "\n\n" + ALPHA_SECTIONS[1]
            + "\n\n## Reuse affordance\n\n" + aff + "\n\n" + ALPHA_SECTIONS[2] + "\n")


def write_fixture(top: Path, plant, build: str) -> tuple[Path, Path]:
    """`(root, stub)`: a map with its foundation and the dossiers `alpha` and `beta`, the build `build`'s
    `build/` folder, a `.memory-tree.conf` declaring the `TOOL` family the ids are read under, and a stub
    `reuse_entries.py` that refuses with the ask's line unless its `mode` file says admit."""
    root = top / "r"
    features = root / "memory" / "map" / "features"
    features.mkdir(parents=True)
    (root / ".memory-tree.conf").write_text('MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n', encoding="utf-8")
    (root / "memory" / "builds" / build / "build").mkdir(parents=True)
    (root / "memory" / "map" / "FOUNDATION.md").write_text(
        "# foundation\n\n" + HEADER.format(f="foundation", t="Foundation") + "\n", encoding="utf-8")
    (features / "alpha.md").write_text(render_alpha(plant), encoding="utf-8")
    (features / "beta.md").write_text(
        "# beta — the second fixture feature\n\n" + HEADER.format(f="beta", t="Beta — the second fixture")
        + "\n\n## Constraints & why\n\nBeta keeps one constraint.\n\n## Reuse affordance\n\n"
        + NONE_LINE.format(f="beta") + "\n", encoding="utf-8")
    stub = root / "stub" / "reuse_entries.py"
    stub.parent.mkdir()
    stub.write_text(STUB, encoding="utf-8")
    (stub.parent / "ask").write_text(ASK_F1, encoding="utf-8")
    (stub.parent / "mode").write_text("refuse" if plant == "ask-open" else "admit", encoding="utf-8")
    return root, stub


def read_snapshot(root: Path) -> dict:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in (root / "memory").rglob("*") if p.is_file()}


def read_calls(stub: Path) -> list[list[str]]:
    log = stub.parent / "calls.jsonl"
    return [json.loads(ln) for ln in log.read_text(encoding="utf-8").splitlines()] if log.is_file() else []


def run_gate_over(root: Path) -> str:
    """The map gate's `test_dossier_holds_no_prose` over the fixture's map, run as the gate runs it."""
    p = subprocess.run([sys.executable, "-c", GATE_RUN, str(KIT_DIR / "test_codebase_map.template.py"),
                        str(root / "memory" / "map")], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", stdin=subprocess.DEVNULL)
    return p.stdout + p.stderr


def check_plant(top: Path, plant: str) -> list[str]:
    """Run one case; AssertionError naming what failed."""
    if plant == "missing-argument":
        for verb in ("apply", "plan"):
            for argv, flag in (([verb, "--unit", FIXTURE_UNIT], "--build"), ([verb, "--build", FIXTURE_BUILD],
                                                                             "--unit")):
                err = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
                with contextlib.redirect_stderr(err):
                    try:
                        rc = main(argv)
                    except SystemExit as exc:
                        rc = exc.code
                err.flush()
                said = err.buffer.getvalue().decode("utf-8")
                assert rc == 2 and f"arguments are required: {flag}" in said, f"{argv}: exit {rc} · {said}"
        return []
    build, unit = ("tOther", "TOOL-tOther-1") if plant == "other-slug" else (FIXTURE_BUILD, FIXTURE_UNIT)
    root, stub = write_fixture(top, plant, build)
    if plant == "bad-values":   # TOOL-dLinkedLibrary-64 AC11: each value refused before any path join
        before = read_snapshot(root)   # TOOL-dLinkedLibrary-74 AC22: a trailing newline, which a `$`-anchored match admits
        for bad_build, bad_unit, named in (("..", unit, ".."), (build, f"{unit}/../y", f"{unit}/../y"),
                                           (f"{build}\n", unit, f"{build}\n"), (build, f"{unit}\n", f"{unit}\n")):
            for verb in (run_apply, run_plan):
                lines, rc = verb(root, FIXTURE_IDS, m.DEFAULT_DECISION_ID_RE, bad_build, bad_unit, **(
                    {"tool": stub} if verb is run_apply else {}))
                assert rc == 2 and len(lines) == 1 and repr(named) in lines[0] and "nothing written" in lines[0], (
                    f"{verb.__name__} --build {bad_build} --unit {bad_unit}: {rc} {lines}")
        assert read_snapshot(root) == before and read_calls(stub) == [], "a refused value wrote"
        return []
    if plant == "other-slug":
        before = read_snapshot(root)
        lines, rc = run_apply(root, FIXTURE_IDS, m.DEFAULT_DECISION_ID_RE, "tMissing", unit, tool=stub)
        assert rc == 2 and lines == [f"{SAY}: refused · --build tMissing names no build folder "
                                     "memory/builds/tMissing · nothing written"], f"apply under tMissing: {rc} {lines}"
        assert not (root / "memory" / "builds" / "tMissing").exists(), "the absent build folder was made"
        assert read_snapshot(root) == before and read_calls(stub) == [], "apply under tMissing wrote"
    lines, rc = run_apply(root, FIXTURE_IDS, m.DEFAULT_DECISION_ID_RE, build, unit, tool=stub)
    today = datetime.date.today().isoformat()
    record_rel = f"memory/builds/{build}/build/{today}-build-{unit}-dossier-alpha.md"
    alpha = root / "memory" / "map" / "features" / "alpha.md"
    names = lambda: [c[c.index("--name") + 1] for c in read_calls(stub)]  # noqa: E731
    assert rc == 0, f"apply exited {rc}: {lines}"
    if plant in ("move", "ask-open"):
        want = (f"# alpha — the dossier's prose, moved from memory/map/features/alpha.md\n\n**Serves:** research "
                f"{unit}\n**Caused-by:** {unit}\n\n" + "\n\n".join([ALPHA_PRE, *ALPHA_SECTIONS[:2], "## Reuse affordance\n\n" + AFF_PROSE,
                                             ALPHA_SECTIONS[2]]) + "\n")
        got = (root / record_rel).read_text(encoding="utf-8")
        assert got == want, f"the moved record differs:\n{got}"
        kept = ("# alpha — the first fixture feature\n\n" + HEADER.format(f="alpha", t="Alpha — the first fixture")
                + f"\n\nProse: {record_rel}\n\n## Reuse affordance\n\n" + "\n".join([*SEAM_ONE, SEAM_TWO]) + "\n")
        assert alpha.read_text(encoding="utf-8") == kept, f"the kept dossier differs:\n{alpha.read_text(encoding='utf-8')}"
    if plant == "move":
        assert names() == ["alpha-1", "alpha-2"], f"propose calls {names()}"
        text = read_calls(stub)[0][read_calls(stub)[0].index("--text") + 1]
        assert text == "MUST reuse alpha.one — reuse for the first need; extend via the first point, wrapped", text
        nodes = m.read_feature_nodes(FIXTURE_IDS, root=root)
        assert [(n.tag, n.title, n.path) for n in nodes] == [
            ("feature.alpha", "Alpha — the first fixture", "memory/map/features/alpha.md"),
            ("feature.beta", "Beta — the second fixture", "memory/map/features/beta.md")], nodes
    elif plant == "ask-open":
        for name in ("alpha-1", "alpha-2"):
            assert any(ln.startswith(f"not proposed · {name} · ") and ASK_F1 in ln for ln in lines), lines
        assert not list((root / "memory" / "builds").rglob("*-reuse-proposal-*")), "a proposal was filed"
        before = read_snapshot(root)
        (stub.parent / "mode").write_text("admit", encoding="utf-8")
        again, rc = run_apply(root, FIXTURE_IDS, m.DEFAULT_DECISION_ID_RE, build, unit, tool=stub)
        assert rc == 0 and names() == ["alpha-1", "alpha-2"], f"the later apply: {rc} {names()} {again}"
        after = {k: v for k, v in read_snapshot(root).items() if "-reuse-proposal-" not in k}
        assert after == before, "the later apply changed a dossier or a moved record"
    elif plant == "seam-long":
        size = len(f"MUST reuse {LONG_SEAM}".encode("utf-8"))
        assert len(LONG_SEAM.encode("utf-8")) == 700 and size > read_block_budget(), size
        assert f"not proposed · alpha-2 · {size} bytes" in lines, lines
        assert names() == ["alpha-1"], f"propose calls {names()}"
        assert "seam: " + LONG_SEAM in alpha.read_text(encoding="utf-8"), "the long seam was lost"
    elif plant == "none-affordance":
        assert names() == [], f"a none block was proposed: {names()} {lines}"
        assert m.read_affordance_paragraphs(alpha.read_text(encoding="utf-8")) == [
            ("none", (NONE_LINE.format(f="alpha"),))], "the none block was not kept"
    elif plant == "twice":
        before = read_snapshot(root)
        again, rc = run_apply(root, FIXTURE_IDS, m.DEFAULT_DECISION_ID_RE, build, unit, tool=stub)
        assert rc == 0 and read_snapshot(root) == before and not any(ln.startswith("wrote ") for ln in again), again
        assert names() == ["alpha-1", "alpha-2"], f"a second apply proposed again: {names()}"
    elif plant == "prose-back":
        texts = {p.stem: p.read_text(encoding="utf-8") for p in alpha.parent.glob("*.md")}
        assert m.scan_prose_offenders(texts) == [], "the block apply kept is named"
        assert "ok   test_dossier_holds_no_prose" in run_gate_over(root), run_gate_over(root)
        with open(alpha, "a", encoding="utf-8") as f:
            f.write("\n## Gaps\n\nThe gap came back.\n")
        beta = alpha.parent / "beta.md"
        beta.write_text(beta.read_text(encoding="utf-8").replace(
            m.AFFORDANCE_HEADING + "\n", m.AFFORDANCE_HEADING + "\n\nProse came back under the heading.\n"),
            encoding="utf-8")
        texts = {p.stem: p.read_text(encoding="utf-8") for p in alpha.parent.glob("*.md")}
        assert m.scan_prose_offenders(texts) == ["alpha", "beta"], m.scan_prose_offenders(texts)
        said = run_gate_over(root)
        assert "FAIL test_dossier_holds_no_prose" in said, said
    elif plant == "other-slug":
        assert (root / record_rel).is_file() and (root / record_rel).read_text(encoding="utf-8").split("\n")[2] == (
            f"**Serves:** research {unit}"), f"no {record_rel} serving {unit}: {lines}"  # census: kept cause-writer fixture: the record head its plant reads back
        calls = read_calls(stub)
        assert calls and all(c[c.index("--build") + 1] == build and c[c.index("--unit") + 1] == unit
                             for c in calls), f"propose calls {calls}"
        filed = list((root / "memory" / "builds").rglob("*-reuse-proposal-*"))
        assert len(filed) == len(calls) and all(p.parent == root / "memory" / "builds" / build / "build"
                                                for p in filed), f"proposal records {filed}"
    return [ln if ln.startswith(SAY) else f"{SAY}: {ln}" for ln in lines]


def run_fixture(plant) -> tuple[list[str], int]:
    """`--fixture [--plant <case>]`: each case (every one with no plant) under the system temp directory."""
    if plant is not None and plant not in PLANTS:
        return [f"{SAY}: refused · no plant {plant!r}: the plants are {', '.join(PLANTS)}"], 2
    from deviation_join import remove_tree  # noqa: E402  memory-tree's fixture helper
    out, failed = [], 0
    for case in [plant] if plant else PLANTS:
        top = Path(tempfile.mkdtemp(prefix="dm-"))
        try:
            out += check_plant(top, case) + [f"{SAY}: fixture {case} · PASS"]
        except AssertionError as exc:
            out += [f"{SAY}: fixture {case} · FAIL · {exc}"]
            failed += 1
        finally:
            remove_tree(top)
    return out, 1 if failed else 0


def build_parser() -> argparse.ArgumentParser:
    """`plan` and `apply`, each requiring `--build` and `--unit`, as `reuse_entries.py#build_parser` parses
    `propose`."""
    ap = argparse.ArgumentParser(prog="dossier_move.py", allow_abbrev=False)
    sub = ap.add_subparsers(dest="verb", required=True)
    for verb in ("plan", "apply"):
        p = sub.add_parser(verb, allow_abbrev=False)
        p.add_argument("--build", required=True)
        p.add_argument("--unit", required=True)
    return ap


def main(argv) -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    if argv[:1] == ["--fixture"] and (len(argv) == 1 or (len(argv) == 3 and argv[1] == "--plant")):
        lines, rc = run_fixture(argv[2] if len(argv) == 3 else None)
    elif argv[:1] in (["plan"], ["apply"]):
        args = build_parser().parse_args(argv)  # exits 2 naming a missing flag, before any tree resolves
        try:
            root = m.require_adopted_root()
        except m.MapError as exc:
            print(f"{SAY}: refused · {exc}", file=sys.stderr)
            return 2
        import map_extractors as ext  # noqa: E402  the project's inventory ids
        id_re = getattr(ext, "DECISION_ID_RE", m.DEFAULT_DECISION_ID_RE)
        lines, rc = (run_plan if args.verb == "plan" else run_apply)(root, ext.inventory_ids(), id_re, args.build,
                                                                      args.unit)
    else:
        print("\n\n".join(__doc__.split("\n\n")[1:3]).replace("<kit>", m.kit_rel()), file=sys.stderr)
        return 2
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
