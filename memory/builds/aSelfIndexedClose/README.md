---
slug: aSelfIndexedClose
opened: 2026-12-29
status: OPEN
ids: TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2
---

# aSelfIndexedClose — an unattended close commits its own record, and a fold brief renders as its instructions say

## The problem this build exists to solve

On 2026-12-29 the first unattended run of an adopter, SDR's `aCleanLint` on gov at f25b0536, met every
Definition-of-Done item and then ended at check 69. Its close had staged a flake record and committed without rendering
the build index, so the adopter's pre-commit hook refused the commit and a person finished the landing by hand. Gov never
sees this: its own policy file sets `memory.staged-render = "on"`, so gov's hook renders the index into that commit. The
default is `off`. In the same run a fold brief written as the unit harness orders was refused by the renderer.

## Expected improvements

- An unattended close in an adopter with the default policy commits its record with no person at its last step.
- A fold or revision brief written as the instructions say renders on the first try.

## Detriments if this is not built

- Each run whose bar leaves a flake or leg-tail record stops at its last step in every adopter that keeps the default.
- Each fold that needs the spec writer costs a refused render and a guess at what the brief lacks.

## Build-level rules

- No spec audit is declared for this build.
- Every test runs in a scratch repository. `C:/projects/sdr` is read and never written.
- The merge into main and the push wait for the owner. No slow suite runs without the owner's typed opt-in.
- On 2026-12-30 the owner typed "Open the run", to a question that offered a run ending at a hand-off, with no merge and no
  branch push. The run ends at `--handoff`, never at a landing.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-29 · streams tooling
ids TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2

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
| briefs | `2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md` |
| card ref | `refs/gov/builds/aSelfIndexedClose/card` |
<!-- /gen:build-routes -->
