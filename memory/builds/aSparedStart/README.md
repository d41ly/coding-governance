---
slug: aSparedStart
opened: 2026-12-27
ids: TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3
status: OPEN
---

# aSparedStart — three hook packs stop costing time they give nothing for

## The problem this build exists to solve

Two hook packs ran out of their 10 s budget about 3,300 times between 2026-12-22 and 2026-12-27 on node a, some nine hours of
waiting, and neither had anything to say. A third pack does nothing outside an act, yet it fails closed, so when a busy
machine cannot start it within 5 s the owner's call is refused. In two of the three a killed run records nothing, so the
next call pays again.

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
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3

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
| run state | `RUN.md` |
| briefs | `2026-12-27-prompt-TOOL-aSparedStart-1-brief.md` |
| card ref | `refs/gov/builds/aSparedStart/card` |
<!-- /gen:build-routes -->
