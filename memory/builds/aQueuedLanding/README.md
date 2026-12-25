---
slug: aQueuedLanding
opened: 2026-12-23
ids: TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 TOOL-aQueuedLanding-3
---

# aQueuedLanding — landings take turns, and a skipped bar leaves its reds with the build that skipped it

## The problem this build exists to solve

Any move of main, even one record file, voids a merge another build has prepared, and nothing queues landings: main moved 12 times
under one build's landing. Seven builds landed on an owner override between 14 and 22 December 2026, and nothing lists the reds each
one left for the next. This build answers `TOOL-aCountedHours-14`. It is attended and authorizes no unattended run.

## Expected improvements

- Two builds that prepare together land one after the other, and neither prepares twice.
- A landing whose holder died blocks nobody for long.
- A build that lands on an override owns the list of what it did not prove.

## Detriments if this is not built

- Every landing beside another repeats its merge and its bar.
- The next build pays for a red it did not make.

## Build-level rules

- The owner said on 2026-12-22 "Start all fixes that can run in parallel, dont wait", and chose no spec audit for this family of fixes.
- Every test runs in a scratch repository against a scratch remote. Nothing is pushed to this repository's origin.
- The merge and the push wait for the owner.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 TOOL-aQueuedLanding-3

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aQueuedLanding-1 — the landing ticket: one build at a time holds the right to land](spec/2026-12-23-spec-TOOL-aQueuedLanding-1.md) | 1 | 2 | CLOSED | rev-4 | 2026-12-24 |
| [TOOL-aQueuedLanding-2 — an override of the bar files the reds it leaves as one ask of the overriding build](spec/2026-12-23-spec-TOOL-aQueuedLanding-2.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-24 |
| [TOOL-aQueuedLanding-3 — the carry check reads a build's own merge of the default branch by its first parent](spec/2026-12-23-spec-TOOL-aQueuedLanding-3.md) | 2 | 1 | CLOSED | rev-2 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 78 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 TOOL-aQueuedLanding-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aQueuedLanding-1`, `TOOL-aQueuedLanding-2` | no |
| 2 | `TOOL-aQueuedLanding-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aQueuedLanding-2-2-builder.md`, `2026-12-24-prompt-TOOL-aQueuedLanding-2-1-prompt-writer.md` and 34 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-24-build-TOOL-aQueuedLanding-2-deviation-24.md`, `2026-12-24-build-TOOL-aQueuedLanding-2-deviation-23.md` and 25 more under build/ |
| red-fix | `2026-12-24-build-TOOL-aQueuedLanding-1-red-fix-1.md` |
| widen | `2026-12-24-build-TOOL-aQueuedLanding-1-widen-6.md`, `2026-12-23-build-TOOL-aQueuedLanding-3-widen-4.md` and 4 more under build/ |
| research | `2026-12-23-build-TOOL-aQueuedLanding-1-reuse-scout.md`, `2026-12-23-build-TOOL-aQueuedLanding-1-research-concept-test.md` and 1 more under build/ |
| logs | `2026-12-23-build-TOOL-aQueuedLanding-3-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-aQueuedLanding-2-1-acceptance-ledger.md` and 1 more under build/ |
| card ref | `refs/gov/builds/aQueuedLanding/card` |
<!-- /gen:build-routes -->
