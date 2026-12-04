---
slug: aHonedLegs
opened: 2026-12-02
ids: TOOL-aHonedLegs-1 TOOL-aHonedLegs-3 TOOL-aHonedLegs-4 TOOL-aHonedLegs-5 TOOL-aHonedLegs-6 TOOL-aHonedLegs-7 TOOL-aHonedLegs-8 TOOL-aHonedLegs-9 TOOL-aHonedLegs-10 TOOL-aHonedLegs-11 TOOL-aHonedLegs-12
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
- **Spec set, classified 2026-12-02**: `TOOL-aHonedLegs-3` MISSING, authored and built;
  `TOOL-aHonedLegs-4` MISSING, authored and built; `TOOL-aHonedLegs-5`, the shell plant rows of
  the installed self-test, MISSING, authored and built.
- **Same end outcome.** An alternative that holds, re-tiers, narrows, guards, waives or raises a
  ceiling is listed as a coverage trade and never recommended.
- **Measured, not inferred.** Each leg is run alone by its manifest argv, and every figure cites
  its command and run. The owner ruled the readings be taken beside the measurement session's
  running bar, so each is labelled contended.
- **Nothing lands in this session.** Commits stay on `branch/two-leg-speed-design-d51d7c`; a
  landing is a later request of the owner's and runs the bar.
- **Slow suites run only on the owner's typed opt-in** for this session (`help/slow-suites.md`); a
  refused suite is reported as not measured.

## Parked decisions

- Each recommendation is proposed to the owner and adopted by nobody here.

<!-- roster:units -->

| # | Unit | Tier | Mechanism |
|---|---|---|---|
| 1 | `TOOL-aHonedLegs-3` | 1 | the deviation join strips every revision in one awk process and runs its pickaxe logs concurrently, its lines unchanged |
| 2 | `TOOL-aHonedLegs-4` | 1 | the render self-test starts its fixture children concurrently and reads each result in today's order |
| 3 | `TOOL-aHonedLegs-5` | 1 | the installed self-test starts the plant rows of a table concurrently and grades them in table order |

The design record, with both cost profiles, the alternatives and the recommendations, is a research
record under `build/` that serves the three units.

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-02 · streams tooling
ids TOOL-aHonedLegs-1 TOOL-aHonedLegs-3 TOOL-aHonedLegs-4 TOOL-aHonedLegs-5 TOOL-aHonedLegs-6 TOOL-aHonedLegs-7 TOOL-aHonedLegs-8 TOOL-aHonedLegs-9 TOOL-aHonedLegs-10 TOOL-aHonedLegs-11 TOOL-aHonedLegs-12

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aHonedLegs-3 — the deviation join strips its texts in one awk process and runs its pickaxe logs concurrently](spec/2026-12-02-spec-TOOL-aHonedLegs-3.md) | 1 | 1 | CLOSED | rev-1 | 2026-12-02 |
| [TOOL-aHonedLegs-4 — the render self-test starts its fixture children concurrently and reads each result in today's order](spec/2026-12-02-spec-TOOL-aHonedLegs-4.md) | 2 | 1 | CLOSED | rev-1 | 2026-12-02 |
| [TOOL-aHonedLegs-5 — the installed self-test starts the plant rows of a table concurrently and grades them in table order](spec/2026-12-02-spec-TOOL-aHonedLegs-5.md) | 3 | 1 | CLOSED | rev-1 | 2026-12-03 |
<!-- /gen:build-units -->

Records: 10 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aHonedLegs-3 TOOL-aHonedLegs-4 TOOL-aHonedLegs-5.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aHonedLegs-3` | no |
| 2 | `TOOL-aHonedLegs-4` | no |
| 3 | `TOOL-aHonedLegs-5` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-02-prompt-TOOL-aHonedLegs-5-brief.md`, `2026-12-02-prompt-TOOL-aHonedLegs-4-brief.md` and 1 more under prompts/ |
| reviews | `2026-12-03-review-TOOL-aHonedLegs-3-closing-diff-review-round1.md` (CLEAN WITH FIXES) |
| widen | `2026-12-03-build-TOOL-aHonedLegs-5-widen-1.md` |
| research | `2026-12-02-build-TOOL-aHonedLegs-3-2-two-leg-design.md` |
| logs | `2026-12-03-build-TOOL-aHonedLegs-5-1-acceptance-ledger.md`, `2026-12-03-build-TOOL-aHonedLegs-3-agent-ledger.md` and 2 more under build/ |
| open asks | `BACKLOG.md`, 0 open |
| card ref | `refs/gov/builds/aHonedLegs/card` |
<!-- /gen:build-routes -->
