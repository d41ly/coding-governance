---
slug: dBlankedReceipt
opened: 2026-12-14
ids: DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2
authorized-by: prompt
status: OPEN
---

# dBlankedReceipt — a seed rule govkit reads, and a descriptor key govkit does not read refused

## The problem this build exists to solve

Receipt sync in an adopter reds on `tools/memory-tree/build-readme-slot-limits.txt`. The memory-tree
kit names that file and its high-water sibling with `path =`, a key no `[[files]]` reader in govkit
reads, so both rules claim nothing and the kit's `**` rule installs both as `engine`. The receipt
records gov's bytes; the kit's adopter then blanks the ceilings as designed, and the engine hash reds.
Selfcheck grades a rule's `role` against `ROLE_KINDS` but never its keys, so the typo shipped silent.
The owner's prompt and the measurements are recorded under `prompts/`.

## Expected improvements

- Both memory-tree files install as `seed`, so receipt sync grades neither after the adopter blanks one.
- An adopter whose receipt already says `engine` for them heals at its next `govkit update`.
- `govkit selfcheck` refuses any descriptor key its table does not declare, and a rule with no source.

## Detriments if this is not built

- Every adopter of the memory-tree kit carries a red receipt-sync leg it cannot clear by hand.
- The next misspelled descriptor key ships as silently as this one did.

## Build-level rules

- **Classification (M2)**: two units, MISSING at open, specced by the spec-writer role.
- Both units edit shipped kits, so both are Tier-2.
- No write into any adopter repository: the adopter heals through its own `govkit update`.
- No spec audit: the prompt asks for none, and a run may not opt itself in.

## Parked decisions

- none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `DEPL-dBlankedReceipt-1` | the memory-tree kit's two seed rules name their files through `include`, and a receipt row recorded `engine` for either re-roles to `seed` at the adopter's next `update` |
| 2 | `DEPL-dBlankedReceipt-2` | `govkit selfcheck` refuses a descriptor key its table does not declare, and a `[[files]]` rule that names no source |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-14 · streams deployer
ids DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 4 bound to this build, across 2 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: none — 0 of 0 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| briefs | `2026-12-14-prompt-DEPL-dBlankedReceipt-1-brief.md`, `2026-12-14-prompt-DEPL-dBlankedReceipt-1-2-orienter.md` and 1 more under prompts/ |
| disposition | `2026-12-14-build-DEPL-dBlankedReceipt-1-disposition-1.md` |
| card ref | `refs/gov/builds/dBlankedReceipt/card` |
<!-- /gen:build-routes -->
