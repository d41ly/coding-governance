---
slug: aLighterUnit
opened: 2026-12-23
ids: TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 TOOL-aLighterUnit-5 TOOL-aLighterUnit-6 TOOL-aLighterUnit-7
---

# aLighterUnit — a unit of a build carries less paper

## The problem this build exists to solve

The review in aCountedHours found that each unit of a large build pays for work that builds nothing: a spec for a
small repair, a full spec that goes stale before its unit starts, three to six commits, and texts that order an act
the guards refuse. This build changes the method, the charter, the harness and the role texts so that a unit pays
for one spec when it is due and for at most two commits. It is attended and authorizes no unattended run.

## Expected improvements

- A small repair of a built unit is a fix pass with a record, and no spec is written for it.
- A later unit is specced when its parents are built or being built, so its spec does not go stale.
- A unit makes at most two commits outside its fix passes.

## Detriments if this is not built

- The next large build pays the same hours again, and two owner rulings of 2026-12-22 stay unbuilt.

## Build-level rules

- The four units share the method text, so they build one after another, in their declared order.
- The owner ruled on asks 16 and 17 of aCountedHours on 2026-12-22. Those rulings are built and not reopened.
- The owner declined a spec audit for this family of fixes. One closing diff review covers the four units.
- Eight sibling sessions build other asks of aCountedHours. `tools/workflows/tier2-review.js`, `tools/roles/handoff.py` and
  `tools/hooks/scratch-guard.js` belong to fix-guards, and `tools/unattended/unattended.sh` belongs to fix-driver.
- Nothing is merged into main or pushed from this build. The owner decides its landing.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 4 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4 TOOL-aLighterUnit-5 TOOL-aLighterUnit-6 TOOL-aLighterUnit-7

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aLighterUnit-1 — a finding below a blocker, and a repair of a just-built unit, is a fix pass](spec/2026-12-23-spec-TOOL-aLighterUnit-1.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-23 |
| [TOOL-aLighterUnit-2 — a unit's spec is written when its parents are built or being built](spec/2026-12-23-spec-TOOL-aLighterUnit-2.md) | 2 | 2 | CLOSED | rev-3 | 2026-12-23 |
| [TOOL-aLighterUnit-3 — a unit takes two commits: its pass, and one records commit](spec/2026-12-23-spec-TOOL-aLighterUnit-3.md) | 3 | 2 | CLOSED | rev-3 | 2026-12-23 |
| [TOOL-aLighterUnit-4 — four texts that sent agents into a refusal say the right thing](spec/2026-12-23-spec-TOOL-aLighterUnit-4.md) | 4 | 2 | CLOSED | rev-5 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 82 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aLighterUnit-1 TOOL-aLighterUnit-2 TOOL-aLighterUnit-3 TOOL-aLighterUnit-4.

Ids whose spec moved past its audited revision: none — 0 of 4 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aLighterUnit-1` | no |
| 2 | `TOOL-aLighterUnit-2` | no |
| 3 | `TOOL-aLighterUnit-3` | no |
| 4 | `TOOL-aLighterUnit-4` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aLighterUnit-4-fix-3.md`, `2026-12-24-prompt-TOOL-aLighterUnit-4-fix-2.md` and 38 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aLighterUnit-4-diff-review-round3.md`, `2026-12-24-review-TOOL-aLighterUnit-1-diff-review-round2.md` and 1 more under reviews/ |
| deviation | `2026-12-24-build-TOOL-aLighterUnit-4-deviation-21.md`, `2026-12-23-build-TOOL-aLighterUnit-4-deviation-19.md` and 20 more under build/ |
| red-fix | `2026-12-24-build-TOOL-aLighterUnit-4-red-fix-6.md`, `2026-12-24-build-TOOL-aLighterUnit-4-red-fix-5.md` and 4 more under build/ |
| widen | `2026-12-24-build-TOOL-aLighterUnit-4-widen-5.md`, `2026-12-23-build-TOOL-aLighterUnit-4-widen-4.md` and 3 more under build/ |
| research | `2026-12-23-build-TOOL-aLighterUnit-1-research-four-designs.md` |
| logs | `2026-12-23-build-TOOL-aLighterUnit-4-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-aLighterUnit-3-1-acceptance-ledger.md` and 3 more under build/ |
| open asks | `BACKLOG.md`, 3 open |
| card ref | `refs/gov/builds/aLighterUnit/card` |
<!-- /gen:build-routes -->
