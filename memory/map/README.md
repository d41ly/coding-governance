# memory/map — the self-verifying codebase map

Feature dossiers whose machine claims are CI-verified against live code inventories, a
generated system map, and a git-range digest. Kit: `tools/codebase-map/` (coding-governance);
inventories: `tools/codebase-map/map_extractors.py`; gate: see `.codebase-map.conf` GATE_FILE.

## Layout
- `FOUNDATION.md` — shared-substrate claims (same contract as a dossier).
- `baseline.txt` — shrink-only ratchet baseline, a ledger population (backfill inventory; never add new keys).
- `affordance-exempt.txt` — shrink-only grace list, a ledger population, for dossiers predating `## Reuse affordance`
  (seeded at adoption; a new dossier is never graced, a touch drops entries).
- `features/<feature>.md` — one dossier per feature: first ```toml fence = machine claims, the
  `feature.<name>` node; then a `Prose:` line naming the record its prose moved to and the
  `## Reuse affordance` block, and no other prose (gate-enforced; `tools/codebase-map/dossier_move.py apply`).
- `generated/` — `inventories.json` (keys-only) + `MAP.md` (claimant-annotated) + `CARDS.md`
  (one byte-capped card per feature, from its toml fence alone) + `symbols.json`
  (reuse-recall index — only when the SYMBOL tier is declared in map_extractors.py); regenerate
  with `python tools/codebase-map/gen_map.py --write`, never hand-edit.

## How to claim (quickstart)
1. You add an inventoried moving part -> the gate fails naming the key.
2. Claim it in the owning dossier's toml fence (create the dossier from any existing one).
3. Shared substrate -> claim in `FOUNDATION.md` instead.
4. Claim edits stale `generated/MAP.md` -> run `python tools/codebase-map/gen_map.py --write`
   in the same commit (`--check` to verify).
5. Digest any range: `python tools/codebase-map/map_diff.py <base>..<head>` (`--verbose` for files).

## Rules
- Claims are exact keys, gate-enforced BOTH directions (a claim naming a dead key fails too).
- Path globs are digest-only, never gated; overlap is legal (multi-claim >= 1 owner).
- Shared mega-modules are described in the record a dossier's `Prose:` line names and in its reuse
  entries (`features/<feature>.reuse.toml`), never glob-claimed.
- Substantial work touching an undossiered feature creates its dossier at design time.
- New dossiers must record a reuse decision in `## Reuse affordance`: one
  `seam: <id> — reuse for <need>; extend via <point>` line per seam this feature is reused through,
  or `none — <why feature-specific>` (presence gated, content not). BEFORE building, the reuse
  scout reads the house index, `python tools/codebase-map/house_index.py`, and records the existing seam to
  wire through instead of reinventing it, as `<date>-build-<id>-reuse-scout-<x>.md`.
- Dossier prose carries no present-tense typed count of an inventory population (gate-enforced,
  digits only). Remedy, one of: freeze it as a past-tense reading that cites the record which
  measured it; point at the file that owns it; or rewrite the sentence without it.
- Measured history lives in the record that measured it. A dossier states each constraint and its
  reason in the present tense and cites that record's id; when, where and on which node a figure was
  measured, and the incident behind a rule, stay in the record, never copied into the dossier.
