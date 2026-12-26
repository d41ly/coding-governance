---
slug: aStraightErrand
opened: 2026-12-26
status: OPEN
ids: TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-3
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
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aStraightErrand-1 TOOL-aStraightErrand-2 TOOL-aStraightErrand-3

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 14 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-26-prompt-TOOL-aStraightErrand-1-brief.md`, `2026-12-26-prompt-TOOL-aStraightErrand-1-8-builder.md` and 7 more under prompts/ |
| research | `2026-12-26-build-TOOL-aStraightErrand-1-replay-results.md`, `2026-12-26-build-TOOL-aStraightErrand-1-replay-protocol.md` and 3 more under build/ |
| card ref | `refs/gov/builds/aStraightErrand/card` |
<!-- /gen:build-routes -->
