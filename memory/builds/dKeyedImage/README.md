---
slug: dKeyedImage
opened: 2026-12-24
ids: TOOL-dKeyedImage-1
---

# dKeyedImage — a counted pin's `-2` step writes, restores and stages its before-image under its own id

## The problem this build exists to solve

dMendedShelf's round-2 closing review (H1) found that `conf_pins_home_dir.py`, the up of the three
`<entry>/<pin>-pin-to-ledger-2` steps, ends in the frozen predecessor's up, which writes the
before-image under the predecessor's id. The walk reads images by the row's own id, so
`govkit update --write` stages none of the step's writes and a rollback stages none of its restores.
The same record's M1 and M2 found no bar check runs the program, and a rollback refusal no spec states.

## Expected improvements

- The `-2` image lands at the `-2` id, so update and rollback stage what the step writes and restores.
- A `-2` down restores only what a `-2` up wrote.
- An arm runs every phase of the program, and the census exempts none of them.

## Detriments if this is not built

- An adopter commits a receipt reading `applied` over a conf the index still shows holding the pin.
- A rollback leaves its restores unstaged, and a witness stop names an image that is not there.

## Build-level rules

- One unit, Tier-2: it edits the shipped govkit, memory-tree and codebase-map kits.
- Based on dMendedShelf's branch at `8674b893`; it lands with or before that build, since the `-2` rows freeze once landed.
- `conf_pins_to_ledger.py` keeps its frozen blob.
- No spec audit: the task asks for none.

## Parked decisions

- none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dKeyedImage-1` | `conf_pins_home_dir.py` keys its before-image to the `-2` id and gains a down; the three rows' down argv repoint to it; walk, rollback and selftest arms red first |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 1 unit(s) · node d · opened 2026-12-24 · streams tooling
ids TOOL-dKeyedImage-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dKeyedImage-1 — a counted pin's `-2` step writes, restores and stages its before-image under its own id](spec/2026-12-24-spec-TOOL-dKeyedImage-1.md) | 1 | 2 | INPROGRESS | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 7 bound to this build, across 3 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dKeyedImage-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dKeyedImage-1` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md`, `2026-12-24-prompt-TOOL-dKeyedImage-1-3-spec-writer.md` and 2 more under prompts/ |
| deviation | `2026-12-24-build-TOOL-dKeyedImage-1-deviation-2.md`, `2026-12-24-build-TOOL-dKeyedImage-1-deviation-1.md` |
| logs | `2026-12-24-build-TOOL-dKeyedImage-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/dKeyedImage/card` |
<!-- /gen:build-routes -->
