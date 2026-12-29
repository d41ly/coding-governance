---
slug: aParaphrasedWitness
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-29
ids: TOOL-aParaphrasedWitness-1 TOOL-aParaphrasedWitness-2 TOOL-aParaphrasedWitness-3
authorized-by: prompt
caused-by: 6b479739-1863-4042-94e3-1220e2837740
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
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-29 · streams tooling
ids TOOL-aParaphrasedWitness-1 TOOL-aParaphrasedWitness-2 TOOL-aParaphrasedWitness-3

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aParaphrasedWitness-1 — the kickoff-facts step is retired to a successor whose witness asks only that the facts were moved](spec/2026-12-29-spec-TOOL-aParaphrasedWitness-1.md) | 1 | 2 | CLOSED | rev-5 | 2026-12-29 |
<!-- /gen:build-units -->

Records: 41 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aParaphrasedWitness-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aParaphrasedWitness-1` | no |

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
| briefs | `2026-12-29-prompt-TOOL-aParaphrasedWitness-1-spec-brief.md`, `2026-12-29-prompt-TOOL-aParaphrasedWitness-1-fold.md` and 20 more under prompts/ |
| reviews | `2026-12-29-review-TOOL-aParaphrasedWitness-1-diff-review-round3.md` (CLEAN WITH FIXES), `2026-12-29-review-TOOL-aParaphrasedWitness-1-diff-review-round2.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| deviation | `2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-9.md`, `2026-12-29-build-TOOL-aParaphrasedWitness-1-deviation-8.md` and 7 more under build/ |
| leg-tail | `2026-12-29-build-TOOL-aParaphrasedWitness-1-leg-tail-1.md` |
| flake | `2026-12-29-build-TOOL-aParaphrasedWitness-1-flake-2.md`, `2026-12-29-build-TOOL-aParaphrasedWitness-1-flake-1.md` |
| research | `2026-12-29-build-TOOL-aParaphrasedWitness-1-reuse-scout-a.md` |
| logs | `2026-12-29-build-TOOL-aParaphrasedWitness-1-seen-red.md`, `2026-12-29-build-TOOL-aParaphrasedWitness-1-runlog-123eaad4.md` and 1 more under build/ |
| open asks | `BACKLOG.md`, 2 open |
| card ref | `refs/gov/builds/aParaphrasedWitness/card` |
<!-- /gen:build-routes -->
