---
slug: aLeanOrder
opened: 2026-12-26
ids: TOOL-aLeanOrder-1 TOOL-aLeanOrder-2 TOOL-aLeanOrder-3 TOOL-aLeanOrder-4
authorized-by: prompt
---

# aLeanOrder — the least a role agent must be told to go straight to its job

## The problem this build exists to solve

A role agent holds four texts before it acts: its role file, a slice of the charter, a slice of the build method and its
work order. The build aStraightErrand measured that builders spend 45 to 47 percent of their time on something other than
building, and spec writers 56 to 68 percent, and it fixed the end of a builder's pass alone. Nobody has measured which of those
texts an agent needs, which do nothing, and which send it off its job.

## Expected improvements

- A tested answer, for each role tried, to which instructions an agent needs, which do nothing and which hurt.
- Several designs of the order and the role text, run against each other on real past tasks, builders and spec writers alike.
- The winner, confirmed on tasks no design was tuned on, as the default method of the role agents.

## Detriments if this is not built

- Every unit goes on paying for reading that changes nothing, once per role.
- The spec writer, the role with the largest share of time off its job, stays as it is.
- Text is added to role files and orders with no way to tell what it costs.

## Build-level rules

- A design's losing condition is committed before its first run, and every run is listed, the losers included.
- A run that replays a past task works in a scratch clone and never writes to this repository, its origin or another worktree.
- At most three replays run at once, the bound this project's settings give agents.
- No slow suite runs without the owner's typed opt-in; one that is owed is named at the wrap-up.
- The build aStraightErrand keeps its records and its open decisions; this build reads them and changes none.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aLeanOrder-1` | the spec writer's order says that it is complete, holds the form of a spec, leaves the checks to its dispatcher and sets a call budget, by default |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aLeanOrder-1 TOOL-aLeanOrder-2 TOOL-aLeanOrder-3 TOOL-aLeanOrder-4

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aLeanOrder-1 — the spec writer's order says it is complete, what a spec's form is, and its call budget](spec/2026-12-27-spec-TOOL-aLeanOrder-1.md) | — | 2 | CLOSED | rev-5 | 2026-12-27 |
<!-- /gen:build-units -->

Records: 43 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aLeanOrder-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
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
| the units | the units table above |
| briefs | `2026-12-27-prompt-TOOL-aLeanOrder-1-9-fix-brief.md`, `2026-12-27-prompt-TOOL-aLeanOrder-1-8-fix-brief.md` and 17 more under prompts/ |
| reviews | `2026-12-27-review-TOOL-aLeanOrder-1-diff-review-round3.md` (CLEAN WITH FIXES), `2026-12-27-review-TOOL-aLeanOrder-1-diff-review-round2.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| deviation | `2026-12-27-build-TOOL-aLeanOrder-1-deviation-4.md`, `2026-12-27-build-TOOL-aLeanOrder-1-deviation-3.md` and 2 more under build/ |
| red-fix | `2026-12-27-build-TOOL-aLeanOrder-1-red-fix-2.md`, `2026-12-27-build-TOOL-aLeanOrder-1-red-fix-1.md` |
| disposition | `2026-12-28-build-TOOL-aLeanOrder-1-disposition-1.md` |
| widen | `2026-12-27-build-TOOL-aLeanOrder-1-widen-6.md`, `2026-12-27-build-TOOL-aLeanOrder-1-widen-5.md` and 4 more under build/ |
| flake | `2026-12-28-build-TOOL-aLeanOrder-1-flake-1.md` |
| research | `2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md`, `2026-12-27-build-TOOL-aLeanOrder-1-trial-instruments.md` and 3 more under build/ |
| logs | `2026-12-27-build-TOOL-aLeanOrder-1-runlog-d1e0eb5d.md`, `2026-12-27-build-TOOL-aLeanOrder-1-1-acceptance-ledger.md` |
| open asks | `BACKLOG.md`, 3 open |
| card ref | `refs/gov/builds/aLeanOrder/card` |
<!-- /gen:build-routes -->
