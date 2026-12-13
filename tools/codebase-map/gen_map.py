"""Generate / check / seed / scaffold the codebase-map artifacts (codebase-map kit).

Run from the ADOPTING repo's root (`<kit>` is this kit's install prefix; --help prints it resolved):

    python <kit>/gen_map.py --scaffold        # one-time: map tree + seeded baseline
    python <kit>/gen_map.py --write           # (re)render generated/ to disk
    python <kit>/gen_map.py --check           # byte-compare (LF-normalized); exit 1
    python <kit>/gen_map.py --seed-baseline   # rewrite baseline.txt from unclaimed
    python <kit>/gen_map.py --seed-affordance-baseline [--out <path>]  # grace today's dossiers (adopt)
    python <kit>/gen_map.py --seed-affordances --top 10 # worklist: undeclared hot seams
    python <kit>/gen_map.py --feature-nodes [-]  # each dossier header as its feature.<name> node, JSON
    python <kit>/gen_map.py --dossiers        # each dossier, its claims and attributed paths, JSON

Requires a filled <kit>/map_extractors.py (the template refuses an empty EXTRACTORS).
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import os
import sys
from pathlib import Path

# `abspath`, NOT `resolve()`: this insert decides which path string `map_lib.__file__` carries,
# and map_lib.kit_dir()/the gate template both use abspath. Under a junctioned kit dir resolve()
# yields the LINK TARGET, so this entrypoint would stamp one prefix into the byte-compared
# artifacts while the gate re-renders another — a permanently STALE gate whose own printed
# remedy re-writes the wrong spelling and never converges (measured).
sys.path.insert(0, str(Path(os.path.abspath(__file__)).parent))

try:  # a non-UTF-8 stdout (stripped CI locale) must degrade a non-ASCII print, not crash it
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except (AttributeError, ValueError):
    pass

import map_extractors as ext  # noqa: E402
import map_lib as m  # noqa: E402
import coverage_join as cj  # noqa: E402 - memory-tree's, on the path map_lib's import appends

IDS = ext.inventory_ids()
ID_RE = getattr(ext, "DECISION_ID_RE", m.DEFAULT_DECISION_ID_RE)


def _diff_cmd(conf: dict[str, str]) -> str:
    """The digest command for the scaffolded map README. A CONFIGURED value wins — an adopter may
    legitimately spell it `uv run python …` — but only when the `…/map_diff.py` it names actually
    resolves from the repo root. A truthy-but-stale value used to beat the prefix-correct fallback,
    and the documented adoption path (`cp` the example, THEN run the adopter) is exactly the path
    that leaves the example's root-spelled map_diff path in place: measured at a `tools/`-prefixed
    install, the scaffolded README shipped a digest command naming a file that does not exist. A
    path the kit prints must resolve, so an unresolvable one is treated as absent."""
    configured = (conf.get("MAP_DIFF_CMD") or "").strip()
    root = m.repo_root()
    named = [tok for tok in configured.split() if tok.endswith("map_diff.py")]
    if configured and named and (root / named[-1]).is_file():
        return configured
    fallback = f"python {m.kit_rel()}/map_diff.py"
    if configured:
        print(
            f"note: MAP_DIFF_CMD names {named[-1] if named else 'no map_diff.py'}, which does not "
            f"resolve from {root} — the map README will use {fallback!r} instead. Fix the conf."
        )
    return fallback


def _usage() -> str:
    """This module's docstring with `<kit>` resolved to the real install prefix, so every command
    argparse prints is copy-pasteable from the repo root rather than only true at a root install."""
    return __doc__.replace("<kit>", m.kit_rel())

_FOUNDATION_SKELETON = """# foundation — the shared substrate (not a feature)

```toml
feature = "foundation"
title = "Foundation — shared substrate claimed outside any single feature"
status = "shipped"
streams = ["architecture"]
decisions = []

[claims]
{claims}
[paths]
globs = [
]
```

## Claim policy

Claim here only what is genuinely shared substrate (sanitization boundaries, shared transport
seams, ops tooling, the registries themselves). Feature-shaped items belong in
`features/<feature>.md` dossiers. Everything else waits in `baseline.txt` (shrink-only).
"""

_README = """# {map_root} — the self-verifying codebase map

Feature dossiers whose machine claims are CI-verified against live code inventories, a
generated system map, and a git-range digest. Kit: `{kit}/` (coding-governance);
inventories: `{kit}/map_extractors.py`; gate: see `.codebase-map.conf` GATE_FILE.

## Layout
- `FOUNDATION.md` — shared-substrate claims (same contract as a dossier).
- `baseline.txt` — shrink-only ratchet baseline, a ledger population (backfill inventory; never add new keys).
- `affordance-exempt.txt` — shrink-only grace list, a ledger population, for dossiers predating `## Reuse affordance`
  (seeded at adoption; a new dossier is never graced, a touch drops entries).
- `features/<feature>.md` — one dossier per feature: first ```toml fence = machine claims, the
  `feature.<name>` node; then a `Prose:` line naming the record its prose moved to and the
  `## Reuse affordance` block, and no other prose (gate-enforced; `{kit}/dossier_move.py apply`).
- `generated/` — `inventories.json` (keys-only) + `MAP.md` (claimant-annotated) + `CARDS.md`
  (one byte-capped card per feature, from its toml fence alone) + `symbols.json`
  (reuse-recall index — only when the SYMBOL tier is declared in map_extractors.py); regenerate
  with `{regen}`, never hand-edit.

## How to claim (quickstart)
1. You add an inventoried moving part -> the gate fails naming the key.
2. Claim it in the owning dossier's toml fence (create the dossier from any existing one).
3. Shared substrate -> claim in `FOUNDATION.md` instead.
4. Claim edits stale `generated/MAP.md` -> run `{regen}`
   in the same commit (`--check` to verify).
5. Digest any range: `{diff_cmd} <base>..<head>` (`--verbose` for files).

## Rules
- Claims are exact keys, gate-enforced BOTH directions (a claim naming a dead key fails too).
- Path globs are digest-only, never gated; overlap is legal (multi-claim >= 1 owner).
- Shared mega-modules are described in the record a dossier's `Prose:` line names and in its reuse
  entries (`features/<feature>.reuse.toml`), never glob-claimed.
- Substantial work touching an undossiered feature creates its dossier at design time.
- New dossiers must record a reuse decision in `## Reuse affordance`: one
  `seam: <id> — reuse for <need>; extend via <point>` line per seam this feature is reused through,
  or `none — <why feature-specific>` (presence gated, content not). BEFORE building, the reuse
  scout reads the house index, `python {kit}/house_index.py`, and records the existing seam to
  wire through instead of reinventing it, as `<date>-build-<id>-reuse-scout-<x>.md`.
- Dossier prose carries no present-tense typed count of an inventory population (gate-enforced,
  digits only). Remedy, one of: freeze it as a past-tense reading that cites the record which
  measured it; point at the file that owns it; or rewrite the sentence without it.
- Measured history lives in the record that measured it. A dossier states each constraint and its
  reason in the present tense and cites that record's id; when, where and on which node a figure was
  measured, and the incident behind a rule, stay in the record, never copied into the dossier.
"""


def derive_readme_values() -> dict:
    conf = m.load_conf()
    return {"map_root": conf["MAP_ROOT"], "kit": m.kit_rel(), "regen": m.regen_cmd(), "diff_cmd": _diff_cmd(conf)}


def _render_readme() -> str:
    """The map README from `_README`, the one render `--scaffold` writes and `--write`/`--check` own
    as an artifact, so a literal change reaches the copy instead of rotting it (TOOL-dLinkedLibrary-25 S1)."""
    return _README.format(**derive_readme_values())


class _Kept(dict):
    """A format map leaving a field today's `_README` does not fill as written."""

    def __missing__(self, key):
        return "{" + key + "}"


def _read_past_readmes() -> set:
    """Every render of `_README` as this file held it at a commit of its own history, under today's values
    (TOOL-dLinkedLibrary-52 S38): the bytes a README the kit wrote can hold. Empty where this file is not
    tracked under the repository root. One `git log` and one `git cat-file --batch`, run only where the
    README differs from today's render."""
    import ast
    import subprocess
    root = m.repo_root()
    try:
        rel = Path(os.path.abspath(__file__)).relative_to(root).as_posix()
    except ValueError:
        return set()
    log = subprocess.run(["git", "-C", str(root), "log", "--format=%H", "--", rel], capture_output=True,
                         encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    shas = log.stdout.split() if log.returncode == 0 else []
    if not shas:
        return set()
    out = subprocess.run(["git", "-C", str(root), "cat-file", "--batch"], capture_output=True,
                         input="".join(f"{s}:{rel}\n" for s in shas).encode("utf-8")).stdout
    values, renders, at = _Kept(derive_readme_values()), set(), 0
    while at < len(out):
        end = out.index(b"\n", at)
        head = out[at:end].split()
        at = end + 1
        if len(head) != 3 or head[1] != b"blob":
            continue
        blob, at = out[at:at + int(head[2])], at + int(head[2]) + 1
        try:
            tree = ast.parse(blob.decode("utf-8"))
        except (SyntaxError, UnicodeDecodeError, ValueError):
            continue
        for node in tree.body:
            if (isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "_README" for t in node.targets)
                    and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str)):
                try:
                    renders.add(m.lf(node.value.value.format_map(values)))
                except (ValueError, IndexError, AttributeError):
                    pass
    return renders


def _artifacts() -> dict[Path, str]:
    inventories = ext.all_inventories()
    tree = m.load_map_tree(IDS, decision_id_re=ID_RE)
    owners = m.owners_of(tree)
    gen_dir = m.map_root() / "generated"
    arts = {
        m.map_root() / "README.md": _render_readme(),
        gen_dir / "inventories.json": m.render_inventories_json(inventories, IDS),
        gen_dir / "MAP.md": m.render_map_md(inventories, IDS, owners, tree.baseline),
        gen_dir / "CARDS.md": m.render_cards_md(tree, IDS),
    }
    # SYMBOL recall tier (optional): render symbols.json only when the project declares symbol
    # extractors and they yield symbols — an opted-out repo gets no artifact and no gate demand.
    symbols = getattr(ext, "all_symbols", list)()
    if symbols:
        arts[gen_dir / "symbols.json"] = m.render_symbols_json(symbols)
    arts[gen_dir / "annotations.json"] = _render_annotation_index()
    return arts


def _render_annotation_index() -> str:
    """TOOL-dLinkedLibrary-4 S5: `generated/annotations.json`, the stdout of the memory-tree kit's
    `annotations.py index`, run as a process from the repo root and never imported, so this kit holds no
    second parser of a note; `[]` where the tree holds none. The kit is found through `map_lib`'s inline
    resolver, which an adopter's own `map_extractors.py` may not carry; MapError naming memory-tree where
    it does not resolve or the verb fails."""
    import subprocess
    try:
        kit = m.resolve_kit_dir("memory-tree", "annotations.py", Path(os.path.abspath(__file__)).parent)
    except LookupError as exc:
        raise m.MapError(f"the annotation index needs the memory-tree kit's annotations.py: {exc}") from None
    p = subprocess.run([sys.executable, str(kit / "annotations.py"), "index"], cwd=str(m.repo_root()),
                       capture_output=True, stdin=subprocess.DEVNULL)
    if p.returncode != 0:
        said = p.stderr.decode("utf-8", "replace").strip().splitlines()
        raise m.MapError(f"the memory-tree kit's annotations.py index exited {p.returncode}: "
                         f"{said[-1] if said else 'no message'}")
    return p.stdout.decode("utf-8").replace("\r\n", "\n")


def _write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    print(f"wrote {path}")


def _seed_baseline() -> None:
    inventories = ext.all_inventories()
    tree = m.load_map_tree(IDS, decision_id_re=ID_RE)
    cov = cj.compute_coverage(inventories, m.owners_of(tree), {k: () for k in IDS})
    sha, why = m.LL.read_head_sha(m.repo_root())
    if not sha:
        raise m.MapError(f"--seed-baseline: {why}, so the seeded rows have no sha to carry")
    _write(m.map_root() / m.BASELINE_FILE, m.render_baseline(cov.unclaimed, IDS, sha))
    print(f"baseline: {sum(len(v) for v in cov.unclaimed.values())} unclaimed keys")


def _seed_affordance_baseline(out: str | None = None) -> None:
    """Seed affordance-exempt.txt from the EXISTING dossiers lacking the `## Reuse affordance`
    section — the mirror of --seed-baseline. Makes adoption/re-adoption green by construction:
    today's dossiers are graced, new ones are not. Shrink-only thereafter (never adds a dossier
    that has the section — it's not an offender). With `out`, the path the ledger factory's
    `seed --home` hands it, the list is written there in the ledger grammar instead: that factory
    has already found the home absent or unarmed, and moves the file into place only when this run
    is live. With `out` and no offender it prints a `dead probe:` line and writes nothing, so the
    factory writes its own unarmed line (TOOL-dWitnessedBar-16 §8 F18)."""
    exempt_path = m.map_root() / m.AFFORDANCE_FILE
    if out is None and exempt_path.exists():
        print(
            f"affordance-exempt.txt already seeded ({exempt_path}) - refusing to re-seed. "
            "Re-seeding would re-grace section-less dossiers added since adoption (masking real "
            "offenders); the list is shrink-only - hand-remove entries, never regenerate."
        )
        return
    tree = m.load_map_tree(IDS, decision_id_re=ID_RE)
    features_dir = m.map_root() / "features"
    texts = {d.feature: (features_dir / f"{d.feature}.md").read_text(encoding="utf-8") for d in tree.dossiers}
    exempt = m.affordance_offenders(texts, frozenset())  # every dossier without a block → graced
    if out is not None and not exempt:
        print(f"dead probe: no dossier lacks the '## Reuse affordance' section, so {m.AFFORDANCE_FILE} graces nothing")
        return
    sha, why = m.LL.read_head_sha(m.repo_root())
    if not sha:
        raise m.MapError(f"--seed-affordance-baseline: {why}, so the seeded rows have no sha to carry")
    _write(Path(out) if out is not None else exempt_path, m.render_affordance_exempt(exempt, sha))
    print(f"affordance-exempt: {len(exempt)} dossier(s) graced")


def _seed_affordances(top: int) -> None:
    """S4b: list the ``top`` highest-fan-in seams no dossier yet declares — the convergence
    worklist. Reads the committed recall corpus (symbols.json + dossiers) via map_lib's corpus reader
    (TOOL-dLinkedLibrary-2 S1), so it needs no live re-extraction; fan-in is computed on demand over the
    covered-layer source."""
    corpus = m.load_corpus()
    if not corpus.has_symbols:
        print("no generated/symbols.json — the SYMBOL recall tier is not adopted; nothing to seed.")
        return
    ref_index = m.build_reference_index(corpus.symbol_files) if corpus.symbol_files else {}
    worklist = m.seed_affordances(corpus, ref_index, top)
    print(f"# seed-affordances: top {top} undeclared seams (fan-in + installs >= {corpus.threshold})")
    if not worklist:
        print("(none — every seam at/above the threshold already declares a ## Reuse affordance)")
        return
    for cand, fanin, installs in worklist:
        print(
            f"- {cand.name}  [fan-in {fanin} | installs {installs} | {cand.kind} | {', '.join(cand.files)}]  "
            f"-> add `seam: {cand.name} - reuse for <need>; extend via <point>` to its dossier"
        )


def _print_feature_nodes(stdin: bool) -> int:
    """TOOL-dLinkedLibrary-19 S1: one JSON object per `FeatureNode`, every dossier `load_map_tree` parses,
    or with `stdin` the one dossier read there through `parse_dossier` under the same ids, its `path` `-`.
    A dossier that does not parse exits 1 naming why, printing no node."""
    try:
        if stdin:
            text = sys.stdin.buffer.read().decode("utf-8")
            nodes = [m.derive_feature_node(m.parse_dossier(text, IDS, decision_id_re=ID_RE, source="<stdin>"), "-")]
        else:
            nodes = m.read_feature_nodes(IDS, decision_id_re=ID_RE)
    except (m.MapError, UnicodeDecodeError) as exc:
        print(f"gen_map: --feature-nodes: {exc}", file=sys.stderr)
        return 1
    for node in nodes:
        print(json.dumps(dataclasses.asdict(node), ensure_ascii=False))
    return 0


def _print_dossiers() -> int:
    """TOOL-dLinkedLibrary-17 S3: one JSON object per dossier `load_map_tree` parses, its repository `path`,
    `feature`, `decisions`, `claims`, `globs` and `paths`, the tracked paths `attribute_paths` attributes to
    it, the project's keyed attributors first. A tree that does not parse, or a listing git refuses, exits 1
    naming why, printing none, as `--feature-nodes` does."""
    import subprocess
    root = m.repo_root()
    try:
        tree = m.load_map_tree(IDS, decision_id_re=ID_RE)
        listing = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], capture_output=True)
        if listing.returncode != 0:
            raise m.MapError(f"git ls-files exited {listing.returncode} at {root}")
        tracked = [p for p in listing.stdout.decode("utf-8").split("\0") if p]
    except (m.MapError, UnicodeDecodeError, OSError) as exc:
        print(f"gen_map: --dossiers: {exc}", file=sys.stderr)
        return 1
    owned = m.attribute_paths(tracked, tree, keyed_attributors=getattr(ext, "KEYED_ATTRIBUTORS", ()))
    features = (m.map_root() / "features").relative_to(root).as_posix()
    for d in tree.dossiers:
        print(json.dumps({"path": f"{features}/{d.feature}.md", "feature": d.feature, "decisions": list(d.decisions),
                          "claims": {k: list(v) for k, v in d.claims.items()}, "globs": list(d.globs),
                          "paths": owned.get(d.feature, [])}, ensure_ascii=False))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=_usage())
    mode = parser.add_mutually_exclusive_group(required=True)
    for flag in ("--scaffold", "--write", "--check", "--seed-baseline",
                 "--seed-affordance-baseline", "--seed-affordances"):
        mode.add_argument(flag, action="store_true")
    mode.add_argument("--feature-nodes", nargs="?", const="", metavar="-",
                      help="one JSON object per dossier header node; `-` reads one dossier from stdin")
    mode.add_argument("--dossiers", action="store_true",
                      help="one JSON object per dossier: its path, feature, decisions, claims, globs and attributed paths")
    parser.add_argument("--top", type=int, default=10, help="--seed-affordances: worklist size (default 10)")
    parser.add_argument("--out", help="--seed-affordance-baseline: write the list here, the path "
                        "legacy_ledger.py seed --home hands it")
    args = parser.parse_args()
    if args.out is not None and not args.seed_affordance_baseline:
        parser.error("--out goes with --seed-affordance-baseline only")
    if args.feature_nodes not in (None, "", "-"):
        parser.error("--feature-nodes takes `-` (one dossier on stdin) or nothing")

    if args.feature_nodes is not None:
        return _print_feature_nodes(args.feature_nodes == "-")
    if args.dossiers:
        return _print_dossiers()

    if args.scaffold:
        map_dir = m.map_root()
        if (map_dir / "FOUNDATION.md").is_file():
            print(
                f"{map_dir} already scaffolded — refusing to overwrite FOUNDATION.md.\n"
                "Resume a partial scaffold with: gen_map.py --seed-baseline && gen_map.py "
                "--write, then copy the gate template to GATE_FILE (or delete the map tree "
                "and re-run --scaffold)."
            )
            return 1
        # Run every extractor BEFORE the first write: the most likely first-run error is an
        # extractor raising on a wrong path, and it must leave ZERO state behind (a half
        # tree wedges the re-run on the refusal above).
        ext.all_inventories()
        claims = "\n".join(f"{inv_id} = []" for inv_id in IDS)
        _write(map_dir / "FOUNDATION.md", _FOUNDATION_SKELETON.format(claims=claims))
        _write(map_dir / "README.md", _render_readme())
        (map_dir / "features").mkdir(parents=True, exist_ok=True)
        _seed_baseline()
        for path, content in _artifacts().items():
            _write(path, content)
        print("scaffolded — next: copy the gate template to GATE_FILE and run it")
        return 0

    if args.seed_baseline:
        _seed_baseline()
        return 0

    if args.seed_affordance_baseline:
        _seed_affordance_baseline(args.out)
        return 0

    if args.seed_affordances:
        _seed_affordances(args.top)
        return 0

    stale = False
    readme = m.map_root() / "README.md"
    for path, fresh in _artifacts().items():
        # TOOL-dLinkedLibrary-52 S38: the README is an artifact only while it holds a render the kit wrote
        if path == readme and path.is_file():
            held = m.lf(path.read_text(encoding="utf-8"))
            if held != fresh and held not in _read_past_readmes():
                print(f"README.md is authored — not rendered: {path} equals no render of the kit's map README")
                continue
        if args.write:
            _write(path, fresh)
        else:
            committed = m.lf(path.read_text(encoding="utf-8")) if path.is_file() else ""
            if committed != fresh:
                print(f"STALE: {path} — regen: {m.regen_cmd()}")
                stale = True
    return 1 if stale else 0


#: set in the environment of a run `GEN_MAP_PYTHON` started, so that run maps and never hands off again
REEXEC_MARK = "GEN_MAP_REEXEC"


def run_declared_python() -> int | None:
    """Hand this run to the interpreter `.codebase-map.conf` names in `GEN_MAP_PYTHON`, or None to
    run here (TOOL-dHomeGraded-3 S1).

    An adopter's extractors import its own application, so the map can only be built where that
    application's packages are installed. Run-gates' regen step and the lander spawn this file under
    the interpreter gov's resolver picks, floored at 3.15 for gov's own code, which an adopter's
    application environment may sit below: adopter ic's extractors import FastAPI from a 3.12 venv. The
    key is a command, split like a shell word list, as `MAP_DIFF_CMD` is: `uv run --project
    services/api python`. The run it starts carries REEXEC_MARK and maps in place. A command that
    cannot start exits 2 naming the key; unset, nothing changes."""
    if os.environ.get(REEXEC_MARK):
        return None
    cmd = (m.load_conf().get("GEN_MAP_PYTHON") or "").strip()
    if not cmd:
        return None
    import shlex
    import shutil
    import subprocess
    argv = shlex.split(cmd, posix=True)
    if not argv:
        return None
    exe = shutil.which(argv[0]) or argv[0]
    try:
        return subprocess.call([exe, *argv[1:], os.path.abspath(__file__), *sys.argv[1:]],
                               env=dict(os.environ, **{REEXEC_MARK: "1"}))
    except OSError as exc:
        print(f"gen_map: GEN_MAP_PYTHON={cmd!r} in {m.CONF_NAME} could not start: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    _handed = run_declared_python()
    sys.exit(main() if _handed is None else _handed)
