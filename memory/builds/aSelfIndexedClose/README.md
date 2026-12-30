---
slug: aSelfIndexedClose
opened: 2026-12-29
ids: TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2
caused-by: 81b2aa47-1a9a-4c2d-bf59-da971690c082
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
**Build status:** CLOSED · 2 unit(s) · node a · opened 2026-12-29 · streams tooling
ids TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aSelfIndexedClose-1 — an unattended close renders and stages the views its records move before it commits](spec/2026-12-29-spec-TOOL-aSelfIndexedClose-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-30 |
| [TOOL-aSelfIndexedClose-2 — the fold and revision instructions order a brief the renderer takes](spec/2026-12-29-spec-TOOL-aSelfIndexedClose-2.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-30 |
<!-- /gen:build-units -->

Records: 28 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aSelfIndexedClose-1 TOOL-aSelfIndexedClose-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aSelfIndexedClose-1`, `TOOL-aSelfIndexedClose-2` | no |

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
| briefs | `2026-12-30-prompt-TOOL-aSelfIndexedClose-2-fix-round1.md`, `2026-12-30-prompt-TOOL-aSelfIndexedClose-2-4-builder.md` and 14 more under prompts/ |
| reviews | `2026-12-30-review-TOOL-aSelfIndexedClose-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-3.md`, `2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-1.md` and 1 more under build/ |
| red-fix | `2026-12-30-build-TOOL-aSelfIndexedClose-2-red-fix-1.md` |
| widen | `2026-12-30-build-TOOL-aSelfIndexedClose-1-widen-3.md`, `2026-12-30-build-TOOL-aSelfIndexedClose-1-widen-2.md` and 1 more under build/ |
| logs | `2026-12-30-build-TOOL-aSelfIndexedClose-2-acceptance-ledger.md`, `2026-12-30-build-TOOL-aSelfIndexedClose-1-role-metrics.tsv` and 2 more under build/ |
| card ref | `refs/gov/builds/aSelfIndexedClose/card` |
<!-- /gen:build-routes -->
