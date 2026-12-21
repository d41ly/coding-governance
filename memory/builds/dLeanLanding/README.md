---
slug: dLeanLanding
opened: 2026-12-20
ids: TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 TOOL-dLeanLanding-5
---

# dLeanLanding — a landing that costs a third of the time, with no check dropped

## The problem this build exists to solve

A landing pays for the full merge bar twice, once at the close and once at the push, and most of that
time checks nothing. The close starts the index generator again for every held suite it files. The bar
starts one process per warned file. Every leg waits its turn because one leg, `leak shapes`, needs a
quiet machine. The close also judges its cheap requirements after the bar, so an unmet one costs the
whole bar again. The design was measured under `aDietedBar` on 2026-12-20, and the owner approved its
units U1 to U4 the same day.

## Expected improvements

- The close files its held-suite asks from one read of the backlog.
- The bar names the units that grew its warned files from one history walk.
- Every leg but `leak shapes` runs beside others again, and `leak shapes` runs alone, so it stops
  failing because of the crowd around it.
- A close with an unmet requirement says so before it starts the bar, and names all of them at once.

## Detriments if this is not built

- Every landing keeps paying for the same reporting work, and for one leg's need for quiet.
- Builds that finish together keep queueing for the one full-bar slot.

## Build-level rules

- No check is dropped, weakened or moved out of the bar. Each unit's verdict lines stay what they were.
- This build edits only `tools/unattended/`, `tools/run-gates/`, `tools/memory-tree/routed_commits.py`,
  `tools/gate-legs.json` and the legs' other readers where a new manifest key needs them, with their
  tests, READMEs, `help/` pages, guides, gotcha classes, kit versions and generated renders.
- Never edited here, because dGradedGrowth holds them: `tools/roles/`, `tools/playbook/` and
  `tools/gate-lint/`. A need there is filed as an ask.
- dGradedGrowth takes the node's one full-bar slot first. This build runs no full bar until that build
  has landed or let the slot go.
- Not built here: stopping a bar early, reusing the close's greens at the push, and speeding up the
  long legs. The owner was given those as separate decisions and has not taken them.
- Classification at BASE (M2): units 1 to 4 MISSING. Units 1 and 4 share the close driver, and units 2
  and 3 share the bar runner, so each pair sequences, and the two pairs are disjoint.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dLeanLanding-1` | U1: the close reads the backlog listing once, and looks every red held suite up in it before it files or reuses an ask |
| 2 | `TOOL-dLeanLanding-2` | U2: one call to the routed-commits walk names the growing unit of every file the bar warns about |
| 3 | `TOOL-dLeanLanding-3` | U3: a manifest key `exclusive` runs a leg alone after the pool drains, `leak shapes` declares it, and the rest of the bar runs at the node's width |
| 4 | `TOOL-dLeanLanding-4` | U4: the close judges every item that does not read the bar's result before the bar, refuses there with all the unmet ones named, and judges them all again after it |
| 5 | `TOOL-dLeanLanding-5` | the closing review's three MEDIUM and two LOW items, closed together: the ask listing's two unarmed refusal branches, the assertion floors and budget rows the arms outgrew, the gates-green one-pass arm, and spec 2's subjects wording |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 5 unit(s) · node d · opened 2026-12-20 · streams tooling
ids TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 TOOL-dLeanLanding-5

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dLeanLanding-1 — the close looks every held-suite ask up in one read of the backlog listing](spec/2026-12-20-spec-TOOL-dLeanLanding-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-21 |
| [TOOL-dLeanLanding-2 — the bar names the unit of every warned file from one history walk](spec/2026-12-20-spec-TOOL-dLeanLanding-2.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-21 |
| [TOOL-dLeanLanding-3 — a manifest key `exclusive` runs a leg alone after the pool drains, so the rest of the bar runs at the node's width](spec/2026-12-20-spec-TOOL-dLeanLanding-3.md) | 2 | 2 | CLOSED | rev-3 | 2026-12-21 |
| [TOOL-dLeanLanding-4 — the close judges every item that does not read the bar before the bar, and refuses there naming every unmet one](spec/2026-12-20-spec-TOOL-dLeanLanding-4.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-21 |
| [TOOL-dLeanLanding-5 — the closing review's five standing minors: two refusal branches armed, floors and budget rows raised to the arms, the one-pass arm, and spec 2's subjects line corrected](spec/2026-12-21-spec-TOOL-dLeanLanding-5.md) | 3 | 2 | CLOSED | rev-2 | 2026-12-21 |
<!-- /gen:build-units -->

Records: 53 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 TOOL-dLeanLanding-5.

Ids whose spec moved past its audited revision: none — 0 of 5 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dLeanLanding-1`, `TOOL-dLeanLanding-2` | no |
| 2 | `TOOL-dLeanLanding-3`, `TOOL-dLeanLanding-4` | no |
| 3 | `TOOL-dLeanLanding-5` | no |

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
| briefs | `2026-12-21-prompt-TOOL-dLeanLanding-5-fold.md`, `2026-12-21-prompt-TOOL-dLeanLanding-5-fold-spec-writer.md` and 17 more under prompts/ |
| reviews | `2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-21-build-TOOL-dLeanLanding-5-deviation-10.md`, `2026-12-21-build-TOOL-dLeanLanding-4-deviation-8.md` and 10 more under build/ |
| red-fix | `2026-12-21-build-TOOL-dLeanLanding-5-red-fix-1.md` |
| disposition | `2026-12-21-build-TOOL-dLeanLanding-5-disposition-1.md` |
| widen | `2026-12-21-build-TOOL-dLeanLanding-5-widen-6.md`, `2026-12-21-build-TOOL-dLeanLanding-4-widen-5.md` and 4 more under build/ |
| leg-tail | `2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-5.md`, `2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-4.md` and 3 more under build/ |
| flake | `2026-12-21-build-TOOL-dLeanLanding-1-flake-2.md`, `2026-12-21-build-TOOL-dLeanLanding-1-flake-1.md` |
| research | `2026-12-21-build-TOOL-dLeanLanding-3-reuse-scout.md` |
| logs | `2026-12-21-build-TOOL-dLeanLanding-5-1-acceptance-ledger.md`, `2026-12-20-build-TOOL-dLeanLanding-4-1-acceptance-ledger.md` and 3 more under build/ |
| card ref | `refs/gov/builds/dLeanLanding/card` |
<!-- /gen:build-routes -->
