---
slug: aLeanOrder
opened: 2026-12-26
status: OPEN
ids: TOOL-aLeanOrder-1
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
| 1 | `TOOL-aLeanOrder-1` | the tested winner, provisional until the trials pick it: what a role agent is handed by default |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aLeanOrder-1

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 9 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-26-prompt-TOOL-aLeanOrder-1-brief.md`, `2026-12-26-prompt-TOOL-aLeanOrder-1-5-spec-writer.md` and 5 more under prompts/ |
| research | `2026-12-26-build-TOOL-aLeanOrder-1-trial-protocol.md`, `2026-12-26-build-TOOL-aLeanOrder-1-replay-sheet.md` |
| card ref | `refs/gov/builds/aLeanOrder/card` |
<!-- /gen:build-routes -->
