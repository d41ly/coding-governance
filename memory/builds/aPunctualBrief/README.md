---
slug: aPunctualBrief
opened: 2027-01-01
ids: TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3
authorized-by: prompt
status: OPEN
---

# aPunctualBrief — the brief a unit was built from is on record before the unit is built

## The problem this build exists to solve

A run hands each builder a written brief and notes that in its run record. The merge bar reads the note at the commit that
built the unit. A note that is missing there, or arrives one commit later, can never be added, so the landing stops and
waits for the owner. The exception list holds 131 such units.

## Expected improvements

- A commit that builds a unit without its note is refused while the fix still takes seconds.
- A builder is handed nothing until the note is committed, so the builder never meets someone else's staged file.
- A note that was written in time and committed late no longer blocks a landing. One that was never written still does.

## Detriments if this is not built

- Every build risks a landing that only the owner can release, hours after the slip that caused it.
- The exception list keeps growing, and a list that only grows stops meaning anything.

## Build-level rules

- The check stays able to fail: no candidate is taken that passes a unit whose note was never written.
- Each candidate is replayed over the exceptions and over the units that pass, before it is chosen.
- No slow suite runs without the owner's typed opt-in; one that is owed is named at the wrap-up.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aPunctualBrief-1` | one reader judges a brief row at a tree, and the commit check refuses a pass commit whose own tree holds no usable one |
| 2 | `TOOL-aPunctualBrief-2` | no builder's work order is handed out until the run record committed at HEAD holds the unit's row |
| 3 | `TOOL-aPunctualBrief-3` | the leg takes a row written in time and committed late, reads the trailered pass commit where its pick was a records commit, and the exception list drops every row this settles |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2027-01-01 · streams tooling
ids TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 5 bound to this build, across 2 record folder(s).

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
| briefs | `2027-01-01-prompt-TOOL-aPunctualBrief-1-spec-brief.md`, `2027-01-01-prompt-TOOL-aPunctualBrief-1-brief.md` and 2 more under prompts/ |
| research | `2027-01-01-build-TOOL-aPunctualBrief-1-cause-census.md` |
| card ref | `refs/gov/builds/aPunctualBrief/card` |
<!-- /gen:build-routes -->
