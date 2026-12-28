---
slug: aSparedStart
opened: 2026-12-27
ids: TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3 TOOL-aSparedStart-4
---

# aSparedStart — three hook packs stop costing time they give nothing for

## The problem this build exists to solve

Two hook packs ran out of their 10 s budget (PINNED 2026-12-27) about 3,300 times between 2026-12-22 and 2026-12-27 on
node a, some nine hours of waiting, and neither had anything to say. A third pack does nothing outside an act, yet it fails
closed, so when a busy machine cannot start it within 5 s (PINNED 2026-12-27) the owner's call is refused. In two of the
three a killed run records nothing, so the next call pays again.

## Expected improvements

- A call is never refused because a pack with nothing to do could not start in time.
- A busy machine loses one hook run to a slow answer, not every run until the machine is quiet.

## Detriments if this is not built

- Every session on a loaded node keeps waiting on hooks that print nothing.
- A plain command keeps being refused by the breaker pack in sessions that hold no act.

## Build-level rules

- No spec audit is declared for this build.
- What a pack decides does not move: the breaker still refuses a broken act, and a census that failed still says so.
- The working-tree policy mirror is never read, which the policy kit's `arm_mirror_readers` gate holds.
- No slow suite runs without the owner's typed opt-in. Each new arm is seen red by a direct check.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3 TOOL-aSparedStart-4

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aSparedStart-1 — a pack names the environment variable it needs, and the dispatcher does not start it without one](spec/2026-12-27-spec-TOOL-aSparedStart-1.md) | 1 | 1 | CLOSED | rev-2 | 2026-12-28 |
| [TOOL-aSparedStart-2 — the annotations hook keeps its answer across refs that cannot change it, and a cut-off read is not retried at once](spec/2026-12-27-spec-TOOL-aSparedStart-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-28 |
| [TOOL-aSparedStart-3 — the process monitor's hook ends inside its pack's budget and always leaves its stamp](spec/2026-12-27-spec-TOOL-aSparedStart-3.md) | 3 | 1 | CLOSED | rev-2 | 2026-12-28 |
<!-- /gen:build-units -->

Records: 39 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aSparedStart-1` | no |
| 2 | `TOOL-aSparedStart-2` | no |
| 3 | `TOOL-aSparedStart-3` | no |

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
| briefs | `2026-12-28-prompt-TOOL-aSparedStart-1-4-reuse-scout.md`, `2026-12-28-prompt-TOOL-aSparedStart-1-3-prompt-writer.md` and 8 more under prompts/ |
| reviews | `2026-12-27-review-TOOL-aSparedStart-1-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-27-build-TOOL-aSparedStart-3-deviation-3.md`, `2026-12-27-build-TOOL-aSparedStart-2-deviation-7.md` and 5 more under build/ |
| red-fix | `2026-12-28-build-TOOL-aSparedStart-2-red-fix-3.md`, `2026-12-27-build-TOOL-aSparedStart-2-red-fix-2.md` and 1 more under build/ |
| widen | `2026-12-27-build-TOOL-aSparedStart-3-widen-4.md`, `2026-12-27-build-TOOL-aSparedStart-2-widen-8.md` and 6 more under build/ |
| leg-tail | `2026-12-28-build-TOOL-aSparedStart-1-leg-tail-2.md`, `2026-12-28-build-TOOL-aSparedStart-1-leg-tail-1.md` |
| flake | `2026-12-28-build-TOOL-aSparedStart-1-flake-2.md`, `2026-12-28-build-TOOL-aSparedStart-1-flake-1.md` |
| research | `2026-12-28-build-TOOL-aSparedStart-1-reuse-scout.md` |
| logs | `2026-12-28-build-TOOL-aSparedStart-1-runlog-7efd9280.md`, `2026-12-28-build-TOOL-aSparedStart-1-role-metrics.tsv` and 2 more under build/ |
| open asks | `BACKLOG.md`, 1 open |
| card ref | `refs/gov/builds/aSparedStart/card` |
<!-- /gen:build-routes -->
