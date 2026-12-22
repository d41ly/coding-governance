---
slug: aCountedHours
opened: 2026-12-22
ids: TOOL-aCountedHours-1 TOOL-aCountedHours-2 TOOL-aCountedHours-3 TOOL-aCountedHours-4 TOOL-aCountedHours-5 TOOL-aCountedHours-6 TOOL-aCountedHours-7 TOOL-aCountedHours-8 TOOL-aCountedHours-9 TOOL-aCountedHours-10 TOOL-aCountedHours-11 TOOL-aCountedHours-12 TOOL-aCountedHours-13 TOOL-aCountedHours-14 TOOL-aCountedHours-15 TOOL-aCountedHours-16 TOOL-aCountedHours-17 TOOL-aCountedHours-18 TOOL-aCountedHours-19 TOOL-aCountedHours-20 TOOL-aCountedHours-21 TOOL-aCountedHours-22 TOOL-aCountedHours-23 TOOL-aCountedHours-24 TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27
status: OPEN
---

# aCountedHours — where the hours of two builds went

## The problem this build exists to solve

dWellOiledMachine and dLinkedLibrary took weeks to build and days to land. The owner asked for every
cause, with its cost, its state on main and a proposed fix. This folder holds that research and one ask
per open fix. It also builds the first fix the owner chose, the repair of the prompt writer, in three
attended units. It authorizes no unattended run.

## Expected improvements

- The next large build waits on fewer of its own checks.
- Each open cause has one ask with an observable end.

## Detriments if this is not built

- The next large build pays the same waits again.

## Build-level rules

- Units 25, 26 and 27 change the roles and hooks kits, in that order, and no other unit does. They share
  one renderer, so they build one after another. Every other fix waits for a build the owner opens.
- The owner declined a spec audit on 2026-12-22. The closing diff review is owed.
- An ask that opens with OWNER DECISION waits for the owner's ruling before anyone builds it.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-22 · streams tooling
ids TOOL-aCountedHours-1 TOOL-aCountedHours-2 TOOL-aCountedHours-3 TOOL-aCountedHours-4 TOOL-aCountedHours-5 TOOL-aCountedHours-6 TOOL-aCountedHours-7 TOOL-aCountedHours-8 TOOL-aCountedHours-9 TOOL-aCountedHours-10 TOOL-aCountedHours-11 TOOL-aCountedHours-12 TOOL-aCountedHours-13
ids TOOL-aCountedHours-14 TOOL-aCountedHours-15 TOOL-aCountedHours-16 TOOL-aCountedHours-17 TOOL-aCountedHours-18 TOOL-aCountedHours-19 TOOL-aCountedHours-20 TOOL-aCountedHours-21 TOOL-aCountedHours-22 TOOL-aCountedHours-23 TOOL-aCountedHours-24 TOOL-aCountedHours-25 TOOL-aCountedHours-26
ids TOOL-aCountedHours-27

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 27 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-22-prompt-TOOL-aCountedHours-25-brief.md`, `2026-12-22-prompt-TOOL-aCountedHours-1-skeptic-start.md` and 23 more under prompts/ |
| research | `2026-12-22-build-TOOL-aCountedHours-1-research-where-the-hours-went.md` |
| logs | `2026-12-22-build-TOOL-aCountedHours-1-findings.tsv` |
| open asks | `BACKLOG.md`, 26 open |
| card ref | `refs/gov/builds/aCountedHours/card` |
<!-- /gen:build-routes -->
