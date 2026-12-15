**Serves:** journal TOOL-dLinkedLibrary-107
**Caused-by:** TOOL-dLinkedLibrary-107

# Edge brief — TOOL-dLinkedLibrary-107's three edges given their mirrors in units 7, 11 and 52

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

`memory/builds/dLinkedLibrary/spec/2026-12-07-spec-TOOL-dLinkedLibrary-107.md` (rev-1) declares three edges in its
section 3 Edges block, and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that spec>` exits 1 on
check 12's reciprocity join: no sibling declares the edge back. Add each mirror to its sibling's Edges block, so the
join holds from both ends. Change nothing in unit 107.

### Items

- **E1 — unit 7.** In `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-7.md`, the bullet
  `**hands-off** external — the repair unit section 8 F6 recommends, ...` becomes `**hands-off**
  `TOOL-dLinkedLibrary-107`` with the same payload in its prose: the `annotations` leg's `--only` arm set, which unit
  107 re-declares as plain `check`. Section 8 F6's recommendation names the id it was filed under,
  `TOOL-dLinkedLibrary-107`. Leave the status line as it stands: a pass merges the unit's `CLOSED` flip separately.
- **E2 — unit 11** (CLOSED). Add `**hands-off** `TOOL-dLinkedLibrary-107`` to
  `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-11.md`'s Edges block, naming what unit 107
  consumes: `check_block_budget`, `derive_touched_blocks`, `derive_long_blocks` and the `untouched-long-blocks` rows.
  This follows `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md`, CLOSED, whose Edges
  gained `hands-off` bullets to units 105 and 106 when they were added. Edges and the revision log only.
- **E3 — unit 52** (DEFERRED). Add `**consumes-from** `TOOL-dLinkedLibrary-107`` to
  `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-52.md`'s Edges block, naming S23, the no-base
  case of the `budget` arm, and S24's banner skip that composes with unit 107's stamp skip. Change none of unit 52's
  S-items: their re-alignment is owed when unit 52 is next.
- Each spec edited gains one section 9 revision line naming this brief, each a rev above its current one. Write no
  numeric fact without an id, a path#symbol, PINNED or DERIVED on its line.

### Acceptance

- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <each of the four specs>` exits 0.
- `python tools/check-spec-tokens.py --spec <each edited spec>` resolves its names.

### Gates

Run no gate leg, no suite and no bar beyond the two checks above.

### Non-goals

- Any edit to unit 107, or to any section of units 7, 11 and 52 but Edges, section 8 F6 of unit 7 and section 9.
