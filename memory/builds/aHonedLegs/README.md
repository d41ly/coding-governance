---
slug: aHonedLegs
opened: 2026-12-02
status: OPEN
ids: TOOL-aHonedLegs-1 TOOL-aHonedLegs-3
---

# aHonedLegs — the merge bar's two costliest legs, profiled, and faster designs that grade the same

## The problem this build exists to solve

Two legs set the merge bar's floor: the govkit acceptance matrix and the routed-commits grader.
aDietedBar's plan would take them off the push floor by holding or re-tiering them, which moves
coverage. The owner ruled that out: both legs are to be sped up for the same end outcome.

## Expected improvements

- A measured cost profile of each leg: where its seconds go, by phase, with process and git counts.
- At least three alternatives per leg that differ in mechanism, each with its equivalence test and
  its invalidation rule.
- One recommendation per leg with its expected wall, for the levers build to build from.

## Detriments if this is not built

- The levers build has no design for its first two levers and builds them as coverage trades or
  not at all.
- The push bar stays floor-bound at the matrix whatever else is trimmed.

## Build-level rules

- **The fixes are built here**, on the owner's instruction of 2026-12-02, quoted in the brief
  under `prompts/`. Each is a specced unit built by its role agent.
- **Spec set, classified 2026-12-02**: `TOOL-aHonedLegs-3` MISSING, to be authored. The
  acceptance-matrix unit is rostered once its profile is read.
- **Same end outcome.** An alternative that holds, re-tiers, narrows, guards, waives or raises a
  ceiling is listed as a coverage trade and never recommended.
- **Measured, not inferred.** Each leg is run alone by its manifest argv, and every figure cites
  its command and run. The owner ruled the readings be taken beside the measurement session's
  running bar, so each is labelled contended.
- **Nothing lands.** Commits stay on `branch/two-leg-speed-design-d51d7c`.
- **Slow suites run only on the owner's typed opt-in** for this session (`help/slow-suites.md`); a
  refused suite is reported as not measured.

## Parked decisions

- Each recommendation is proposed to the owner and adopted by nobody here.

<!-- roster:units -->

| # | Unit | Tier | Mechanism |
|---|---|---|---|
| — | `TOOL-aHonedLegs-2` | 1 | the design record: both cost profiles, the alternatives, the recommendations |
| 1 | `TOOL-aHonedLegs-3` | 1 | the deviation join strips every revision in one awk process and runs its pickaxe logs concurrently, its lines unchanged |

`TOOL-aHonedLegs-2` is not a code change and carries no spec: it is a research record.

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-02 · streams tooling
ids TOOL-aHonedLegs-1 TOOL-aHonedLegs-3

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 1 bound to this build, across 1 record folder(s).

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
| briefs | `2026-12-02-prompt-TOOL-aHonedLegs-3-brief.md` |
| open asks | `BACKLOG.md`, 1 open |
| card ref | `refs/gov/builds/aHonedLegs/card` |
<!-- /gen:build-routes -->
