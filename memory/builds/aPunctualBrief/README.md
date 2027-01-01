---
slug: aPunctualBrief
opened: 2027-01-01
ids: TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3 TOOL-aPunctualBrief-4 TOOL-aPunctualBrief-5 TOOL-aPunctualBrief-6 TOOL-aPunctualBrief-7
authorized-by: prompt
caused-by: 161721c5-1c18-4d0e-a249-10f90a3c6d52
---

# aPunctualBrief — the brief a unit was built from is on record before the unit is built

## The problem this build exists to solve

A run hands each builder a written brief and notes that in its run record. The merge bar reads the note at the commit that
built the unit. A note that is missing there, or arrives one commit later, can never be added, so the landing stops and
waits for the owner. The exception list holds 131 such units.

## Expected improvements

- A commit that builds a unit without its note is refused while the fix still takes seconds.
- A builder is handed nothing until the note is committed, so the builder never meets someone else's staged file.
- A note that was written in time and committed late no longer blocks a landing. One that was never written still does.

## Detriments if this is not built

- Every build risks a landing that only the owner can release, hours after the slip that caused it.
- The exception list keeps growing, and a list that only grows stops meaning anything.

## Build-level rules

- The check stays able to fail: no candidate is taken that passes a unit whose note was never written.
- Each candidate is replayed over the exceptions and over the units that pass, before it is chosen.
- No slow suite runs without the owner's typed opt-in; one that is owed is named at the wrap-up.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aPunctualBrief-1` | one reader judges a brief row at a tree, and the commit check refuses a pass commit whose own tree holds no usable one |
| 2 | `TOOL-aPunctualBrief-2` | no builder's work order is handed out until the run record committed at HEAD holds the unit's row |
| 3 | `TOOL-aPunctualBrief-3` | the leg takes a row written in time and committed late, reads the trailered pass commit where its pick was a records commit, and the exception list drops every row this settles |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2027-01-01 · streams tooling
ids TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3 TOOL-aPunctualBrief-4 TOOL-aPunctualBrief-5 TOOL-aPunctualBrief-6 TOOL-aPunctualBrief-7

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aPunctualBrief-1 — one reader of a brief row, and the commit check that asks it](spec/2027-01-01-spec-TOOL-aPunctualBrief-1.md) | 1 | 2 | CLOSED | rev-4 | 2027-01-01 |
| [TOOL-aPunctualBrief-2 — no builder's work order before the row is committed](spec/2027-01-01-spec-TOOL-aPunctualBrief-2.md) | 2 | 1 | CLOSED | rev-3 | 2027-01-01 |
| [TOOL-aPunctualBrief-3 — the leg stops refusing what history already answers](spec/2027-01-01-spec-TOOL-aPunctualBrief-3.md) | 2 | 2 | CLOSED | rev-4 | 2027-01-01 |
<!-- /gen:build-units -->

Records: 82 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aPunctualBrief-1` | no |
| 2 | `TOOL-aPunctualBrief-2`, `TOOL-aPunctualBrief-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2027-01-01-prompt-TOOL-aPunctualBrief-3-unit-brief.md`, `2027-01-01-prompt-TOOL-aPunctualBrief-3-fix-round1.md` and 34 more under prompts/ |
| reviews | `2027-01-01-review-TOOL-aPunctualBrief-1-diff-review-round2.md` (CLEAN WITH FIXES), `2027-01-01-review-TOOL-aPunctualBrief-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2027-01-01-build-TOOL-aPunctualBrief-3-deviation-9.md`, `2027-01-01-build-TOOL-aPunctualBrief-3-deviation-8.md` and 14 more under build/ |
| red-fix | `2027-01-01-build-TOOL-aPunctualBrief-2-red-fix-2.md`, `2027-01-01-build-TOOL-aPunctualBrief-2-red-fix-1.md` |
| widen | `2027-01-01-build-TOOL-aPunctualBrief-3-widen-6.md`, `2027-01-01-build-TOOL-aPunctualBrief-3-widen-5.md` and 5 more under build/ |
| leg-tail | `2027-01-01-build-TOOL-aPunctualBrief-1-leg-tail-4.md`, `2027-01-01-build-TOOL-aPunctualBrief-1-leg-tail-3.md` and 2 more under build/ |
| flake | `2027-01-01-build-TOOL-aPunctualBrief-1-flake-3.md`, `2027-01-01-build-TOOL-aPunctualBrief-1-flake-2.md` and 1 more under build/ |
| research | `2027-01-01-build-TOOL-aPunctualBrief-1-reuse-scout-a.md`, `2027-01-01-build-TOOL-aPunctualBrief-1-replay.py` and 1 more under build/ |
| logs | `2027-01-01-build-TOOL-aPunctualBrief-3-2-acceptance-ledger.md`, `2027-01-01-build-TOOL-aPunctualBrief-3-1-acceptance-ledger.md` and 7 more under build/ |
| open asks | `BACKLOG.md`, 4 open |
| card ref | `refs/gov/builds/aPunctualBrief/card` |
<!-- /gen:build-routes -->
