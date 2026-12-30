---
slug: aForeignRunner
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-30
ids: TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 TOOL-aForeignRunner-4 TOOL-aForeignRunner-5 TOOL-aForeignRunner-6
authorized-by: prompt
caused-by: fcc28ec5-48fd-4726-b6cd-4be18ea9acc8
---

# aForeignRunner — the remote bar stops failing for reasons only a developer's machine can satisfy

## The problem this build exists to solve

The `remote-ci` bar on main has been red on every push for weeks while every local bar was green, so a real regression on
main could hide behind it. Three legs fail there for reasons in the checks and not in the tree they grade. The causes check
asks a machine that never held a session whether the session exists. The spawn budget counts two forks that only a machine
without the kickoff skill makes. The brief-recorded leg regrades the whole history from nothing and outruns its ceiling.

## Expected improvements

- The `remote-ci` run of a landed commit is green on `record causes`, `spawn budget` and `brief-recorded`.
- Another developer's node grades a build it did not open without a false red.
- A fresh clone grades the brief history inside the ceiling the leg already has.

## Detriments if this is not built

- Remote CI stays red on every push, so nobody reads it and the one verdict no node can skip says nothing.
- Each new build adds its README and its records to the causes red.

## Build-level rules

- No ceiling and no timeout is raised, and no leg is exempted.
- Each fix has a test that was seen failing on the code before it.
- A check that cannot judge a fact here says so, by name and count, and never reads that as a pass.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aForeignRunner-1` | the causes and orphan checks judge a node-local cause only in a clone that could hold it, and elsewhere count and name it as not judged |
| 2 | `TOOL-aForeignRunner-2` | `check-wiring.sh` asks once per run whether the write gate is wired, so a machine without the kickoff skill forks no more than one with it, and the fork counter measures every host alike |
| 3 | `TOOL-aForeignRunner-3` | the shared build-commit walk visits only the commits that name the unit, and the brief-recorded leg reads what the store did not answer in batches, so a cold run fits its ceiling |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-30 · streams tooling
ids TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 TOOL-aForeignRunner-3 TOOL-aForeignRunner-4 TOOL-aForeignRunner-5 TOOL-aForeignRunner-6

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aForeignRunner-1 — a cause this clone cannot know is not judged, and is said](spec/2026-12-30-spec-TOOL-aForeignRunner-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-30 |
| [TOOL-aForeignRunner-2 — the wiring check forks alike on every machine](spec/2026-12-30-spec-TOOL-aForeignRunner-2.md) | 1 | 1 | CLOSED | rev-2 | 2026-12-30 |
| [TOOL-aForeignRunner-3 — a cold brief-recorded run costs a batch, not a process per unit](spec/2026-12-30-spec-TOOL-aForeignRunner-3.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-30 |
<!-- /gen:build-units -->

Records: 48 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aForeignRunner-1 TOOL-aForeignRunner-2 TOOL-aForeignRunner-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aForeignRunner-1`, `TOOL-aForeignRunner-2`, `TOOL-aForeignRunner-3` | no |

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
| briefs | `2026-12-30-prompt-TOOL-aForeignRunner-3-unit-brief.md`, `2026-12-30-prompt-TOOL-aForeignRunner-3-spec-brief.md` and 22 more under prompts/ |
| reviews | `2026-12-30-review-TOOL-aForeignRunner-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-30-build-TOOL-aForeignRunner-3-deviation-6.md`, `2026-12-30-build-TOOL-aForeignRunner-3-deviation-3.md` and 4 more under build/ |
| red-fix | `2026-12-30-build-TOOL-aForeignRunner-1-red-fix-1.md` |
| widen | `2026-12-30-build-TOOL-aForeignRunner-3-widen-3.md`, `2026-12-30-build-TOOL-aForeignRunner-2-widen-2.md` and 2 more under build/ |
| leg-tail | `2026-12-30-build-TOOL-aForeignRunner-1-leg-tail-1.md` |
| flake | `2026-12-30-build-TOOL-aForeignRunner-1-flake-2.md`, `2026-12-30-build-TOOL-aForeignRunner-1-flake-1.md` |
| research | `2026-12-30-build-TOOL-aForeignRunner-3-reuse-scout-a.md`, `2026-12-30-build-TOOL-aForeignRunner-1-causes.md` |
| logs | `2026-12-30-build-TOOL-aForeignRunner-3-seen-red.md`, `2026-12-30-build-TOOL-aForeignRunner-3-1-acceptance-ledger.md` and 5 more under build/ |
| open asks | `BACKLOG.md`, 3 open |
| card ref | `refs/gov/builds/aForeignRunner/card` |
<!-- /gen:build-routes -->
