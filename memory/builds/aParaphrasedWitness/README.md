---
slug: aParaphrasedWitness
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-29
ids: TOOL-aParaphrasedWitness-1
authorized-by: prompt
status: OPEN
---

# aParaphrasedWitness — a reworded kickoff fact no longer reads as an upgrade step that was never applied

## The problem this build exists to solve

The upgrade step `kickoff-manifest/facts-to-overlay` moved the kickoff manifest's facts into the instruction overlay. Its
witness still holds every fact there to the words it had before the move. The lander asks that witness at each landing, so
the first fact anyone reworded, `repo.kickoff.f08`, by the owner on 2026-12-29, was refused before the push. A fact added later would be
refused too.

## Expected improvements

- A kickoff fact can be reworded, added or removed with the declared write command, and the landing goes through.
- The owner's edit of `repo.kickoff.f08` reaches main.

## Detriments if this is not built

- The kickoff facts are frozen: no change to one can land in gov.
- The orientation card keeps telling sessions that a build waits for kickoff's go.

## Build-level rules

- The program of a landed step is frozen. The old step is retired to a successor, as `playbook/adopter-rules-to-overlay` was.
- The successor moves the facts with the predecessor's up, unchanged, and keeps its before-image at its own id. Its witness is new.
- The witness still reads "not applied" on a target whose facts were never moved.
- No other upgrade step changes.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aParaphrasedWitness-1` | the step `kickoff-manifest/facts-to-overlay` retired to a successor whose witness asks only that the manifest's facts were moved, and leaves their wording and their number to the overlay |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-29 · streams tooling
ids TOOL-aParaphrasedWitness-1

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 7 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-29-prompt-TOOL-aParaphrasedWitness-1-spec-brief.md`, `2026-12-29-prompt-TOOL-aParaphrasedWitness-1-brief.md` and 4 more under prompts/ |
| research | `2026-12-29-build-TOOL-aParaphrasedWitness-1-reuse-scout-a.md` |
| card ref | `refs/gov/builds/aParaphrasedWitness/card` |
<!-- /gen:build-routes -->
