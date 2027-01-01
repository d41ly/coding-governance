---
slug: aStraightErrand
opened: 2026-12-26
ids: TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-3 TOOL-aStraightErrand-4 TOOL-aStraightErrand-5 TOOL-aStraightErrand-6 TOOL-aStraightErrand-7 TOOL-aStraightErrand-8 TOOL-aStraightErrand-9
authorized-by: prompt
---

# aStraightErrand — a role agent starts on its job, not on finding out what its job is

## The problem this build exists to solve

The role agents were created so that each does one job. Measured over the 1,200 role agents this node ran between 16 and 26
December 2026, a large part of what they do is something else: finding the task's own code again, reading governance documents,
working out how a record is written, and repeating reads another agent of the same unit has just made. The work order that
dFurnishedOrders built to hand them this is rendered nearly empty on the route sessions use.

## Expected improvements

- One measured answer to where each role's calls, characters and wall time go, and what causes the part that is not its job.
- Candidate fixes tested on real role agents over real past tasks, for speed and for the quality of the result.
- The winner shipped as the default route, in line with the dClosedLoop architecture.

## Detriments if this is not built

- Every unit of every build pays the same rediscovery once per role, up to a dozen times a unit.
- The slots dFurnishedOrders built stay unfilled, and the rest of the dClosedLoop chain builds on them.

## Build-level rules

- A candidate's losing condition is written down before it is run, and the losses are recorded beside the win.
- Agents of a test work in scratch copies and never write to this repository, its origin or another worktree.
- No slow suite runs without the owner's typed opt-in; one that is owed is named at the wrap-up.
- The other builds of the dClosedLoop chain keep their scope. What this build finds for one of them is filed as an ask.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aStraightErrand-1` | one command closes a pass, and the builder's role text sends it there: the winner of the replays |
| 2 | `TOOL-aStraightErrand-2` | a record door's `--help` names the kind's fields, closed sets and one call that passes |
| 3 | `TOOL-aStraightErrand-3` | the commit hook writes the `Gov-*` trailers ahead of the charter's, so a run's own commit is not refused |
| 8 | `TOOL-aStraightErrand-8` | a kept answer and its records belong to one build and unit, so a pass file used again never touches another unit's |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 4 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-3 TOOL-aStraightErrand-4 TOOL-aStraightErrand-5 TOOL-aStraightErrand-6 TOOL-aStraightErrand-7 TOOL-aStraightErrand-8 TOOL-aStraightErrand-9

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aStraightErrand-3 — the commit hook writes the Gov trailers ahead of the charter's](spec/2026-12-26-spec-TOOL-aStraightErrand-3.md) | 1 | 1 | CLOSED | rev-2 | 2026-12-26 |
| [TOOL-aStraightErrand-1 — one command closes a builder's pass](spec/2026-12-26-spec-TOOL-aStraightErrand-1.md) | 2 | 2 | CLOSED | rev-3 | 2026-12-26 |
| [TOOL-aStraightErrand-2 — a record door's help says what the kind wants](spec/2026-12-26-spec-TOOL-aStraightErrand-2.md) | 3 | 1 | CLOSED | rev-3 | 2026-12-26 |
| [TOOL-aStraightErrand-8 — a pass file's state belongs to one build and one unit](spec/2026-12-26-spec-TOOL-aStraightErrand-8.md) | 4 | 1 | CLOSED | rev-2 | 2026-12-26 |
<!-- /gen:build-units -->

Records: 79 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-3 TOOL-aStraightErrand-8.

Ids whose spec moved past its audited revision: none — 0 of 4 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aStraightErrand-3` | no |
| 2 | `TOOL-aStraightErrand-1` | no |
| 3 | `TOOL-aStraightErrand-2` | no |
| 4 | `TOOL-aStraightErrand-8` | no |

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
| briefs | `2026-12-26-prompt-TOOL-aStraightErrand-8-2-builder.md`, `2026-12-26-prompt-TOOL-aStraightErrand-8-1-prompt-writer.md` and 26 more under prompts/ |
| reviews | `2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round2.md` (CLEAN WITH FIXES), `2026-12-26-review-TOOL-aStraightErrand-1-closing-diff-round1.md` (BLOCKED) |
| deviation | `2026-12-26-build-TOOL-aStraightErrand-8-deviation-9.md`, `2026-12-26-build-TOOL-aStraightErrand-8-deviation-8.md` and 14 more under build/ |
| red-fix | `2027-01-01-build-TOOL-aStraightErrand-8-red-fix-6.md`, `2027-01-01-build-TOOL-aStraightErrand-1-red-fix-7.md` and 5 more under build/ |
| widen | `2027-01-01-build-TOOL-aStraightErrand-8-widen-5.md`, `2026-12-26-build-TOOL-aStraightErrand-2-widen-3.md` and 3 more under build/ |
| leg-tail | `2027-01-01-build-TOOL-aStraightErrand-1-leg-tail-12.md`, `2026-12-26-build-TOOL-aStraightErrand-1-leg-tail-9.md` and 6 more under build/ |
| flake | `2027-01-01-build-TOOL-aStraightErrand-1-flake-3.md`, `2027-01-01-build-TOOL-aStraightErrand-1-flake-2.md` and 1 more under build/ |
| research | `2026-12-26-build-TOOL-aStraightErrand-1-reuse-scout.md`, `2026-12-26-build-TOOL-aStraightErrand-1-replay-results.md` and 4 more under build/ |
| logs | `2026-12-26-build-TOOL-aStraightErrand-8-1-acceptance-ledger.md`, `2026-12-26-build-TOOL-aStraightErrand-3-1-acceptance-ledger.md` and 2 more under build/ |
| open asks | `BACKLOG.md`, 5 open |
| card ref | `refs/gov/builds/aStraightErrand/card` |
<!-- /gen:build-routes -->
