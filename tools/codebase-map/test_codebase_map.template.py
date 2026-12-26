"""The codebase-map coverage + freshness gate (codebase-map kit).

Copied from `<kit>/test_codebase_map.template.py` at adoption into the directory named by
`.codebase-map.conf` GATE_FILE — it must live where the project's EXISTING test suite collects
it (zero CI changes: a test file is its own deployment). Also runnable standalone in projects
without a test framework: `python <this file>`. `<kit>` is wherever the kit is installed; the
gate finds it by walking up from itself, and every remedy it PRINTS spells the real prefix.

Remedies when this gate fails on your change:
- claim the new key in the owning `<MAP_ROOT>/features/<feature>.md` (create it from any
  existing dossier — its header, a `Prose:` line and the `## Reuse affordance` block), or
- claim it in `<MAP_ROOT>/FOUNDATION.md` if it is shared substrate;
- `baseline.txt` never gains a key: the gate refuses one the baseline at the branch's base did not
  carry (the merge-base with the remote default branch) — claim it in a dossier instead;
- claim edits: regen artifacts with the command the failure prints (`map_lib.regen_cmd()`).

WHAT THIS GATE DOES NOT CHECK, stated here because a structural check reads as a semantic one to
everybody who did not write it:
- It does not read your CODE. Coverage is over the keys your extractors ENUMERATE, so a feature
  whose extractor does not see it is invisible to this gate and to the map.
- It does not read the PROSE a dossier's `Prose:` line points at, only that the dossier holds none
  and that its claimed keys exist. A record can describe a mechanism that was deleted last month.
- Freshness is a BYTE COMPARE of the artifacts this gate knows how to render. An artifact
  `gen_map.py` writes and this gate does not list is not compared at all — which is
  `TOOL-dTracedLattice-4`, a different unit, and it is why the tier list below is explicit rather
  than derived from the directory.
- A CONDITIONAL tier whose live population is empty compares nothing, and says so on every run
  rather than passing quietly. That announcement is not a verdict about your tree: it means this
  gate had nothing to compare, which is different from having compared and agreed.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path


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


def _kit_dir() -> Path:
    """The kit dir — the directory holding map_lib.py — found from this gate file's own location,
    so the gate still needs no per-project placeholders.

    Two things vary independently. GATE_FILE points at whatever directory the project's test suite
    collects, which may be inside the kit dir or nowhere near it; and the kit dir may sit at any
    PREFIX under the repo root. So each ancestor of this file is probed in order: the ancestor
    itself (gate installed inside the kit dir), `<ancestor>/codebase-map` (the root convention),
    then `<ancestor>/*/codebase-map` (a one-segment prefix such as `<prefix>/`). The walk stops after
    the ancestor holding `.codebase-map.conf` OR `.git`, so it can never leave the project.

    The conf is in that boundary, not just `.git`, because `.git` is absent from perfectly ordinary
    trees — a `git archive` tarball, a docker build whose `.dockerignore` drops it, a vendored
    source drop. Measured with only the `.git` test: in such a tree the walk ran to the filesystem
    root and the `*/codebase-map` glob matched an UNRELATED kit copy outside the project, which the
    module-level import below then loaded and executed — the gate byte-comparing this repo's
    artifacts against a foreign engine at a foreign KIT version. The conf is committed, so it
    survives every export that drops `.git`.

    The kit dir's NAME is still the fixed convention — only its prefix is free. A prefix deeper
    than one segment is deliberately not searched: walking a whole repo downward is slow and
    ambiguous. The failure below names every path it probed, so a deeper install is TOLD what the
    gate looked for instead of being guessed at. `abspath`, not `resolve()`: a junctioned kit dir
    must anchor to the adopting repo, matching map_lib.resolve_root."""
    probed: list[str] = []
    here = Path(os.path.abspath(__file__))
    for parent in here.parents:
        candidates = [parent]
        # TOOL-aRepatriatedFork-46: the root-convention rung is the sibling-kit resolver's, which reads
        # the install receipt before it probes `<ancestor>/codebase-map`, so a renamed kit dir the
        # receipt records is found too. Its miss is recorded, never raised: the glob rung still runs.
        try:
            candidates.append(resolve_kit_dir("codebase-map", "map_lib.py", parent))
        except LookupError as exc:
            probed.append(f"{parent} (the sibling-kit resolver: {exc})")
        candidates += sorted(p for p in parent.glob("*/codebase-map") if p.is_dir())
        for candidate in candidates:
            if (candidate / "map_lib.py").is_file():
                return candidate
            probed.append(str(candidate))
        if (parent / ".codebase-map.conf").is_file() or (parent / ".git").exists():
            break
    raise RuntimeError(
        f"codebase-map kit dir (the directory holding map_lib.py) not found above {here}.\n"
        "Probed:\n  " + "\n  ".join(probed)
    )


sys.path.insert(0, str(_kit_dir()))

import map_extractors as ext  # noqa: E402
import map_lib as m  # noqa: E402
import coverage_join as cj  # noqa: E402 - memory-tree's, on the path map_lib's import appends

INVENTORY_IDS = ext.inventory_ids()
ID_RE = getattr(ext, "DECISION_ID_RE", m.DEFAULT_DECISION_ID_RE)


# ======================================================================================
# Real-tree assertions
# ======================================================================================


def test_every_inventory_key_is_claimed_or_baselined() -> None:
    inventories = ext.all_inventories()
    tree = m.load_map_tree(INVENTORY_IDS, decision_id_re=ID_RE)
    cov = cj.compute_coverage(inventories, m.owners_of(tree), tree.baseline)
    assert cov.clean, (
        "codebase-map coverage violations.\n"
        f"UNCLAIMED (new key? claim it in a feature dossier, or FOUNDATION.md for shared "
        f"substrate; baseline.txt is reserved for the initial backfill): {cov.unclaimed}\n"
        f"STALE CLAIMS (a dossier names a key that no longer exists): {cov.stale_claims}\n"
        f"STALE BASELINE (delete the line — the item is gone): {cov.stale_baseline}\n"
        f"LAZY BASELINE (now claimed — delete its baseline line): {cov.lazy_baseline}"
    )


def test_baseline_never_gains_a_key() -> None:
    """The baseline is SHRINK-ONLY, graded against its own earlier self: a key the baseline at the
    branch's base did not carry is a refusal. The four coverage asserts above cannot see it, since
    moving a claim from a dossier into the baseline keeps every one of them clean.

    UNGRADED, AND SAYS SO, when there is no base to read — no fetched remote default branch, by the remote ladder, or
    no baseline at the base. The compared sha and both sides' key counts print on every graded run,
    so a comparison of the committed file against itself (CI on the landed tip) is visible."""
    root = m.repo_root()
    base, why = cj.resolve_compare_base(root)
    if base is None:
        print(f"     UNGRADED: {why}")
        return
    added, note = cj.derive_baseline_additions(root, base, (m.map_root(root) / "baseline.txt").relative_to(root).as_posix())
    if added is None:
        print(f"     UNGRADED: {note} ({why})")
        return
    print(f"     compared against {base[:12]} ({why}): {note}")
    assert not added, (
        "baseline.txt GAINED keys its base did not carry — claim each in a feature dossier, or "
        "FOUNDATION.md for shared substrate, and delete it from the baseline:\n"
        + "\n".join(f"  {inv}: {key}" for inv, keys in added.items() for key in keys)
    )


def test_dossier_holds_no_prose() -> None:
    """A dossier is its header, its `Prose:` line and its `## Reuse affordance` block: prose moved to the
    record that line names, and grows back nowhere (TOOL-dLinkedLibrary-19 S4)."""
    texts = m.load_dossier_texts(m.map_root())
    texts.pop("foundation", None)
    offenders = m.scan_prose_offenders(texts)
    print(f"     prose gate: {len(texts)} dossier(s) read, {len(offenders)} holding prose")
    assert not offenders, (
        f"dossiers holding prose outside their header, `Prose:` line and '{m.AFFORDANCE_HEADING}' block "
        f"(another `## ` section, prose before it, or a prose paragraph under it): {offenders}\n"
        f"Move it into the record: python {m.kit_rel()}/dossier_move.py apply --build <your build> --unit <your unit>, "
        "or append it to the record "
        "the dossier's `Prose:` line names."
    )


def test_dossier_affordance_present_or_graced() -> None:
    """GRACED presence of the `## Reuse affordance` section: every dossier NOT on the shrink-only
    affordance-exempt list must carry the heading with at least one `seam:` line or a `none`
    declaration. New dossiers are never exempt (the list only shrinks + drops on touch), so a new
    feature is forced to record its reuse decision; the exempt baseline keeps adoption from
    retro-redding an adopter. Content quality is the un-gatable ceiling — reported, never gated."""
    tree = m.load_map_tree(INVENTORY_IDS, decision_id_re=ID_RE)
    features_dir = m.map_root() / "features"
    texts = {
        d.feature: (features_dir / f"{d.feature}.md").read_text(encoding="utf-8")
        for d in tree.dossiers
    }
    offenders = m.affordance_offenders(texts, m.load_affordance_exempt())
    assert not offenders, (
        f"dossiers missing the '{m.AFFORDANCE_HEADING}' section — add a `seam: <id> — reuse for "
        f"<need>; extend via <point>` line per reusable seam, or `none — <why feature-specific>`: "
        f"{offenders}"
    )


def test_dossier_prose_carries_no_typed_count() -> None:
    """No present-tense digit count of an inventory population in dossier prose.

    The map derives every inventory's size into MAP.md, so "the 86 legs" in a dossier is a second
    answer that goes stale on the next leg (charter [derive]). A sentence reading as a past measurement
    is frozen and passes. NOT checked: counts spelled as words, counts inside fences (the toml
    title included) or code spans, and nouns outside the map's inventories.
    """
    texts = m.load_dossier_texts(m.map_root())
    hits: list[str] = []
    candidates = frozen = 0
    for name, text in texts.items():
        found, n_frozen = m.measure_typed_counts(text, INVENTORY_IDS)
        candidates += len(found) + n_frozen
        frozen += n_frozen
        source = "FOUNDATION.md" if name == "foundation" else f"{name}.md"
        hits.extend(f"{source}:{line}: {match}" for line, match in found)
    print(f"     typed-count lint: {candidates} candidate(s) read in {len(texts)} dossier(s), {frozen} frozen")
    assert not hits, (
        "a present-tense count of an inventory population in dossier prose:\n  "
        + "\n  ".join(hits)
        + "\nRemedy, one of: freeze it as a past-tense reading that cites the record which measured "
        "it; point at the file that owns it; or rewrite the sentence without it."
    )


def test_path_derived_keys_are_posix() -> None:
    for inv_id, keys in ext.all_inventories().items():
        offenders = [k for k in keys if "\\" in k]
        assert not offenders, f"{inv_id}: non-POSIX keys {offenders}"


def test_anchor_resolves_at_index() -> None:
    """TOOL-dTotalRecall-125 S4, TOOL-aIndexedAnchor-1: every `[paths].symbols` key a committed dossier carries
    names a definition the INDEX's blob holds, read by `map_diff.read_unheld_anchors`, so a rename in the anchored
    file reds here rather than as one DEAD PROBE for every dossier. Under pre-commit the index is the tree being
    committed, so a merge is graded as merged, not at the branch's old tip; on a clean checkout it equals HEAD.
    Not checked: a dossier no commit reachable from HEAD carries yet, which that reader leaves out; a conflicted
    path, which the index holds at no stage 0 and so reads as undefined; a map whose dossiers carry no `symbols`,
    which has nothing to resolve and reads no history."""
    import map_diff as md  # the kit dir `_kit_dir()` put on the path

    tree = m.load_map_tree(INVENTORY_IDS, decision_id_re=ID_RE)
    if not any(d.symbols for d in tree.dossiers):
        return
    root = m.repo_root()
    unheld = md.read_unheld_anchors(root, tree, m.load_conf(root)["MAP_ROOT"])
    assert unheld is not None, ("the clone is shallow, so no dossier's last commit can be read and no anchor "
                                "resolved; fetch the full history (git fetch --unshallow)")
    assert not unheld, ("a dossier anchors a definition the index does not define; rename the key to the "
                        "definition's new name, or drop it:\n  " + "\n  ".join(unheld))



#: CONDITIONAL TIERS — an artifact whose population may legitimately be empty in an adopting repo.
#: `(tier name, extractor attribute, artifact filename, map_lib renderer)`.
#:
#: THE LIST IS THE MECHANISM, and that is `TOOL-dTracedLattice-2` S3. The reporter below walks THIS
#: list, so adding a tier is adding a row here and nothing else — an author cannot forget to write
#: the reporting line, because there is no reporting line to write. Before this, the symbol tier was
#: an `if symbols:` with no `else`, so an empty population compared nothing and the gate passed,
#: which is indistinguishable from having compared and agreed.
CONDITIONAL_TIERS: list[tuple[str, str, str, str]] = [
    ("symbol", "all_symbols", "symbols.json", "render_symbols_json"),
]

def test_generated_artifacts_are_fresh() -> None:
    inventories = ext.all_inventories()
    tree = m.load_map_tree(INVENTORY_IDS, decision_id_re=ID_RE)
    owners = m.owners_of(tree)
    gen_dir = m.map_root() / "generated"
    fresh = {
        gen_dir / "inventories.json": m.render_inventories_json(inventories, INVENTORY_IDS),
        gen_dir / "MAP.md": m.render_map_md(inventories, INVENTORY_IDS, owners, tree.baseline),
        gen_dir / "CARDS.md": m.render_cards_md(tree, INVENTORY_IDS),
        gen_dir / "annotations.json": m.render_annotation_index(),
    }
    # CONDITIONAL tiers, one record each. A tier that does not run is REPORTED, never omitted: an
    # `if population:` with no `else` compares nothing and passes, which reads exactly like a tier
    # that compared and agreed. Renderers are byte-deterministic (sorted ids, POSIX, LF), so every
    # byte-compare below holds identically on Windows and Linux.
    skipped: list[tuple[str, str, bool]] = []
    for tier, attr, artifact, renderer in CONDITIONAL_TIERS:
        population = getattr(ext, attr, list)()
        path = gen_dir / artifact
        if population:
            fresh[path] = getattr(m, renderer)(population)
        else:
            skipped.append((tier, artifact, path.is_file()))

    regen = m.regen_cmd()  # spelled for THIS install's prefix — a remedy must name a real path

    # ANNOUNCE BEFORE COMPARING. A skip printed after the compare loop is swallowed by the first
    # unrelated staleness failure, and "which tiers did not run" is exactly what a reader needs
    # when something else is red. The refusal below still runs last, because it is a verdict.
    orphaned = [(tier, artifact) for tier, artifact, committed in skipped if committed]
    for tier, artifact, committed in skipped:
        if not committed:
            print(f"skipped {tier} tier — this project declares no live population for it, and no "
                  f"{artifact} is committed, so NOTHING WAS COMPARED for this tier")

    for path, expected in fresh.items():
        assert path.is_file(), f"missing generated artifact {path} — regen: {regen}"
        committed = m.lf(path.read_text(encoding="utf-8"))
        assert committed == expected, f"STALE {path.name} — regen: {regen}"
    assert not orphaned, "\n".join(
        f"DARK {tier} tier — {artifact} IS committed and the live population is EMPTY, so this gate "
        f"compared nothing while a generated artifact sits in the tree claiming to be current. "
        f"Either restore the extractor that produced it, or delete {artifact}. — regen: {regen}"
        for tier, artifact in orphaned)


def derive_unstaged_artifacts() -> list[str]:
    """The generated artifacts the worktree holds differently from the index, repo-relative: fresh in
    the worktree and not staged, so a commit would carry the stale copies. `--precommit` reds on them,
    the check the pre-commit hook made before its leg was derived (TOOL-dWitnessedBar-10 S5). It
    reads the INDEX against the worktree; it does not grade the index's own copies."""
    import subprocess
    gen_dir = m.map_root() / "generated"
    out = subprocess.run(["git", "diff", "--name-only", "--", gen_dir.as_posix()],
                         capture_output=True, text=True, encoding="utf-8", cwd=str(m.repo_root()))
    return [p for p in out.stdout.splitlines() if p.strip()]


# ======================================================================================
# Standalone runner (projects without a test framework)
# ======================================================================================

if __name__ == "__main__":
    # `--precommit`: the commit-time form. Every assertion below, then the regenerated artifacts left
    # unstaged are a failure naming each, since the commit would carry the stale copies.
    precommit = "--precommit" in sys.argv[1:]
    failures = 0
    for fn in (
        test_every_inventory_key_is_claimed_or_baselined,
        test_baseline_never_gains_a_key,
        test_dossier_holds_no_prose,
        test_dossier_affordance_present_or_graced,
        test_dossier_prose_carries_no_typed_count,
        test_path_derived_keys_are_posix,
        test_anchor_resolves_at_index,
        test_generated_artifacts_are_fresh,
    ):
        try:
            fn()
            print(f"ok   {fn.__name__}")
        except AssertionError as exc:
            print(f"FAIL {fn.__name__}\n{exc}")
            failures += 1
    if precommit and not failures:
        unstaged = derive_unstaged_artifacts()
        if unstaged:
            print("FAIL the codebase-map artifacts are fresh in the worktree but NOT staged, so this commit "
                  "carries the stale copies. Stage them:")
            print("\n".join(f"    {p}" for p in unstaged))
            failures += 1
    sys.exit(1 if failures else 0)
