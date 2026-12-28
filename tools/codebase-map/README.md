# codebase-map — a self-verifying feature/inventory map for any repo

An opt-in kit: per-feature **dossiers** whose machine-readable claims are **CI-verified against
live code inventories** (a ratchet — new moving parts fail the gate until claimed; claims naming
dead keys fail too), a **shrink-only baseline** so adoption never blocks work, deterministic
**generated map artifacts** with a byte-compare freshness gate, and a **git-range digest**
(`map_diff`) that answers "what did that merge touch, feature-wise". Operationalizes the
charter's documentation-currency goals with machine enforcement.

Reference implementation extracted from adopter ic (ARCH-dWovenAtlas-1) after a ground-truth mapping
pass and two adversarial reviews; the portable engine (`map_lib.py`) is identical across repos —
project specifics live in exactly two files the adopting repo owns.

## Contents

- `map_lib.py` — the engine: dossier/baseline contract (first ```` ```toml ```` fence), pure
  both-direction coverage, deterministic renderers, digest attribution, fail-closed extractor
  helpers, and the one root resolver (`resolve_root`/`repo_root`). Stdlib-only, at the interpreter floor `python-floor.txt` in gov's lib dir declares.
  A fence may carry one optional top-level key beside its required seven, `stage`, written above
  `[claims]`: a list of non-empty strings, carried on the `Dossier` as `stage` and None where absent,
  and refused naming the key when it is any other shape. The map grades the shape alone; which step
  tags it may name is the loop kit's stage-coverage check's (TOOL-dDeclaredLoop-4).
- `map_extractors.template.py` — the PROJECT layer: the `EXTRACTORS` dict declaring what is
  enumerable in this repo. Filling it well is the whole adoption job — see
  `INVENTORY-DERIVATION.md`.
- `test_codebase_map.template.py` — the gate; copied into the project's existing test dir
  (zero CI changes: a test file is its own deployment). Also runs standalone (`python <file>`).

  Its `test_dossier_prose_carries_no_typed_count` arm refuses a present-tense typed count of an
  inventory population in dossier prose: a digit run before an inventory noun, `key` or `dossier`,
  found by `measure_typed_counts`, unless its sentence reads as a past measurement, which is a hit
  of any pattern in `FROZEN_MARKERS` and is listed there, not here. It prints its
  candidate and frozen counts on every run. The gap it states: it reads digits only, so a count
  spelled as a word ("two legs") passes, and so does a count inside a fence, the toml `title`
  included, or a code span. The template reaches a project only when absent, so an existing
  adopter gets the arm by copying it in.
- `check_gate_coverage.py` — does the INSTALLED gate compare every artifact the engine writes?
  `--list` prints both sets. The adopter's gate is copied once and never again; the engine upgrades
  every time. This reports the SET difference, not a byte diff, because a project is entitled to
  customise its gate — and it states that it cannot tell a deliberate omission from a stale one.
- `gen_map.py` — CLI: `--scaffold · --write · --check · --seed-baseline · --seed-affordance-baseline
  [--out <path>] · --seed-affordances --top N · --feature-nodes [-]`. `--out` writes the grace list
  to the path the ledger factory's `seed --home` hands it, in place of the map root's.
  `--feature-nodes` prints each dossier header as its `feature.<name>` node, one JSON object per
  dossier (`read_feature_nodes`), and `--feature-nodes -` the one dossier read from stdin; the
  playbook kit's `feature` extractor reads every dossier blob through that form, so a header and a
  `gov:feature <tag>` anchor of one tag are one member of the `feature` namespace.

  It writes `generated/inventories.json`, `generated/MAP.md`, `generated/CARDS.md` and, where the
  SYMBOL tier is declared, `generated/symbols.json`. `CARDS.md` holds one card of at most
  `FEATURE_CARD_CAP_BYTES` bytes per feature dossier, rendered by `render_cards_md` from the toml
  fence alone: title, status, streams, path, then decisions, claims and globs, each with its full
  count, and a `cut <n> item(s)` line naming what did not fit. A prose edit never stales it.
  An adopter upgrading past this kit's first `CARDS.md` adds one line to its gate's `fresh`
  mapping, `gen_dir / "CARDS.md": m.render_cards_md(tree, INVENTORY_IDS),`, which is the line
  `check_gate_coverage.py` reds naming until it is there.
- `map_diff.py` — the range digest (`<base>..<head>`), plus `--drop-affordance-exempt` (S4a
  touch-drop).

  Beneath its mixed header figure it prints a `# code:` line and a `# records:` line, split by the
  conf's `RECORD_ROOTS` (directories whose files are records, `memory` here). The CODE line is the
  map's convergence figure; the header also counts record writing, which the map does not claim to
  describe. `RECORD_ROOTS` blank prints an `undeclared` line, and an entry naming no tracked path a
  `DEAD PROBE` line, never a split. `--tree` attributes every tracked file instead of a range and
  prints the header and those lines only; it refuses a range, `--stale-dossiers` and
  `--drop-affordance-exempt`.

  `--stale-dossiers [--json]` lists the feature dossiers OLDER THAN THEIR PATHS: a commit touching
  a path a dossier claims is not an ancestor of the dossier's own last commit. Derived from git
  ancestry, never a stamp or a date. With no range it reads the whole history at HEAD; with
  `<base>..<head>` it lists the dossiers that range touched and did not refresh. Paths under
  `MAP_ROOT` are never a claim, a merge commit carries no paths (a conflict-resolution-only change
  is not seen), `FOUNDATION.md` is not measured, and a shallow clone prints `live` false rather
  than a count. Report only; drift-audit reads it as `dossiers_older_than_their_paths`.
  A dossier may anchor the definitions its prose describes: `[paths]` takes a `symbols` list beside
  `globs`, each `<path>::<qualified name>`. An anchored file is graded by its anchored definitions'
  hashes: a change to it stales the dossier only when an anchored definition's body hash at HEAD
  differs from its hash at the dossier's last commit, so a change beside the definition leaves the
  dossier fresh. Every other claimed path stays on commit ancestry, so its move still stales the
  dossier. A key HEAD does not define exits 1 naming it.

  `--stale-records <record>...` asks the same question of a memory record: is it older than the
  sources it cites (TOOL-dFurnishedOrders-1)? A record's sources are the tracked paths its code spans
  name, a `:<line>` or `#<symbol>` tail cut off. One line per record: `<record> fresh`, `<record>
  stale=<source>@<blob12>`, or `@absent` for a source gone from HEAD, or `<record> unmeasured: <why>`
  for a record untracked or never committed, or a shallow clone. Both modes read one rule,
  `map_lib.measure_claim_staleness`. It reads no map, so it runs with no conf. The kickoff kit's
  `--card --append` and the roles kit's `handoff.py render` read it by subprocess. A path a record only
  mentions counts as cited, so the line is evidence, never a refusal.

  A `<git-common-dir>/codebase-map/reinvention-backlog.md` left in any clone is obsolete: the
  closing-loop mode that appended to it ran on no gate or hook and was deleted, so no tool writes
  or reads that untracked local file again; remove it by hand.
- The recall corpus, `load_corpus` and `seed_affordances` in `map_lib.py` (TOOL-dLinkedLibrary-2
  S1): the map's four recall sources (symbols · inventory keys · affordance seams · shared-seams
  prose), read by `gen_map.py` and `house_index.py`. A symbol is a SEAM when its fan-in (files
  naming it, definers subtracted) plus its install sites, tracked files carrying a `# >>> <name>`
  canonical-copy marker, reaches `SEAM_FANIN_THRESHOLD`, in the house index and in
  `gen_map.py --seed-affordances` alike. The behaviour→seam lookup that once ranked this corpus is
  retired; `help/reuse.md` says what stands where it stood.
- `house_index.py` — the house index a reuse scout reads before any search (TOOL-dLinkedLibrary-2).
  One markdown document per tree, deterministic and run by no agent: `## Steps` (sketch, census,
  search every piece), then shared libraries, canonical copies, symbols at or above the seam
  threshold with their callers, gate legs, bug classes, dossier seams and reuse entries ranked by
  record origin, and the listings the policy list keys `reuse.house-index-dirs` and
  `reuse.house-index-kinds` name (TOOL-dLinkedLibrary-52 S44), its gate legs read through the memory-tree
  kit's `gotchas.py --leg-names` (S42), a slot's `matched` lines capped at 2 KiB (S45); an absent source prints
  `absent — <why>`, and the whole stays under `HOUSE_INDEX_MAX_BYTES`. `--slot <slug> <unit> --role
  <role>` prints a unit's `task:reuse` block from its newest scout record, as `reuse.delivery`
  routes it, which `handoff.py render` hands each work order; `--bench` builds aScoutedSeam's case
  trees and their indexes for the repository's `reuse-bench` experiment entry; `--fixture --plant <case>` runs the
  cases `selftest.py` runs. The user page is `help/reuse.md`.
- `dossier_move.py` — where a dossier's prose goes (TOOL-dLinkedLibrary-19, TOOL-dLinkedLibrary-50).
  `plan --build <slug> --unit <id>` prints each part still to move and each seam with no proposal
  record of that unit as `to propose`, and writes nothing. `apply --build <slug> --unit <id>` moves
  the prose before the first section, every `## ` section and each prose paragraph under
  `## Reuse affordance`, byte for byte and in order, into one record per feature,
  `<MEMORY_ROOT>/builds/<slug>/build/<date>-build-<id>-dossier-<feature>.md`, and leaves the dossier its H1, fence, `Prose:` line and the affordance block's
  `seam` and `none` paragraphs (`read_affordance_paragraphs`). Each seam paragraph is then proposed
  as a reuse entry through the memory-tree kit's `reuse_entries.py propose`, or listed `not
  proposed` with its length (over the `block` budget) or `propose`'s refusal; it stays in the block,
  so a re-run of `apply` files exactly the seams still unproposed. Both flags are required, and
  either verb refuses, exit 2 and before any write, where `<MEMORY_ROOT>/builds/<slug>/` is no
  folder. **Upgrading past codebase-map 1.43, an adopter runs `python <kit>/dossier_move.py apply --build <your build> --unit <your unit>` once**,
  naming one of its own builds and units: the gate's `test_dossier_holds_no_prose` reds every
  dossier still holding prose. `--fixture [--plant <case>]` runs its cases over a throwaway map.
- `adopt-codebase-map.sh --scaffold` — the one-shot adopter.
- `.codebase-map.conf.example` — per-repo conf (MAP_ROOT · GATE_FILE · MAP_DIFF_CMD · GEN_MAP_PYTHON, the interpreter command `gen_map.py` hands itself to when the extractors need the application's own environment).
- `selftest.py` — the kit's own contract check (`python <kit>/selftest.py`).

## Adopt (per project)

1. Copy this directory into the target repo as a directory NAMED `codebase-map` (the fixed name
   the gate resolves — don't rename). Its PREFIX is free: `<root>/codebase-map/` and
   `<root>/<prefix>/codebase-map/` both work, so a repo that keeps its kits under one directory
   needs no exception. Below, `<kit>` is wherever you put it.
2. `cp <kit>/.codebase-map.conf.example .codebase-map.conf` and edit (map root, gate path). It
   goes at the repo ROOT whatever the kit's prefix — it is the marker the kit walks up to find.
3. `cp <kit>/map_extractors.template.py <kit>/map_extractors.py` and declare the
   project's inventories per `INVENTORY-DERIVATION.md` (the adopter scaffolds both files for you
   and stops until they're filled).
4. `<kit>/adopt-codebase-map.sh --scaffold` — scaffolds the map tree, seeds the baseline
   from live inventories, installs + runs the gate (green on a fresh seed, by construction).
5. Commit; add the map section to the kickoff manifest and the DoD line to the governance doc
   (WIRE-INTO-PROJECT §3b).

`map_diff.py` reads only committed artifacts, so no project layer fails closed for it. It
REFUSES (exit 2) when the resolved root carries no `.codebase-map.conf`, rather than reporting
every file UNMAPPED at exit 0 — a confident answer
over a population that was never read is the failure this kit exists to prevent.

## The contract in one paragraph

Claims are exact keys, gated BOTH directions; path globs are digest-only and never gated;
baseline additions are reserved for the initial backfill (shrink-only: the gate refuses a key the
baseline at the branch's merge-base with the remote default branch did not carry, and says
`UNGRADED` when no such base resolves);
a dossier is its header, the toml fence, which is the `feature.<name>` node of the tag system, a
`Prose: <record>` line naming the record its prose moved to, and a GRACED `## Reuse affordance`
block (the seams this feature is reused through — `seam: <id> — reuse for <need>; extend via
<point>` paragraphs — or `none — <why>`; presence gated, content not), and holds no other prose
(`test_dossier_holds_no_prose`); generated artifacts are byte-deterministic (POSIX keys, LF compares, no
timestamps) so the freshness gate cannot flap across platforms; convergence rides the
design pass — substantial work touching an undossiered feature creates its dossier then.

The baseline and the grace list are ledger populations (TOOL-dWitnessedBar-16): `baseline.txt`,
one row per `<inventory> TAB <key>`, and `affordance-exempt.txt`, one row per graced dossier, each
under the header its `[[ledger]]` table in this kit's descriptor renders and read through the
memory-tree kit's ledger factory. A grace list holding no row is its header and the factory's
`# unarmed · dead probe · <sha>` line, which a fresh scaffold with no section-less dossier is given.
The affordance check is graced by the shrink-only `affordance-exempt.txt` (feature names),
seeded from existing dossiers at adoption (`gen_map.py --seed-affordance-baseline`, wired into
the adopter) so it never retro-reds an adopter; a NEW dossier is never exempt, so new work is
always forced to record its reuse decision. The adopter seeds it through the memory-tree kit's
`legacy_ledger.py seed --home <list> -- <gen_map.py --seed-affordance-baseline --out {out}>`
(TOOL-dWitnessedBar-15), which writes it only while it is absent or unarmed, atomically, and prints
`present` on every later adopt, so a re-adopt never graces a dossier added since. A seed that fails
leaves one `# unarmed · <reason> · <sha>` line there, and the next adopt seeds it again.
