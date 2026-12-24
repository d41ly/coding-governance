---
slug: aSharpLatch
opened: 2026-12-23
ids: TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 TOOL-aSharpLatch-3
---

# aSharpLatch — three guards that let the case they name slip past

## The problem this build exists to solve

The review aCountedHours found three small guards with a hole each. The role gate does not see a gate that PowerShell runs
into a variable. Two prompts rendered at the same moment share one file name, and one of them is lost. The closing review
accepts a bug class as new when a record of that name already exists, and the record written next replaces the old one.

## Expected improvements

- A role agent cannot run the merge bar by saving its output in a variable.
- Every rendered prompt keeps its own file.
- A bug class on file gains an instance and is never overwritten.

## Detriments if this is not built

- A role agent spends the time of a full bar that its gate refuses it.
- A review agent works from another agent's task.
- An old bug class loses its text and its gate link again, as in commit `da96a93f02`.

## Build-level rules

- An attended build. It authorizes no unattended run, no merge and no push. The owner decides the landing.
- The owner said on 2026-12-23 "Start all fixes that can run in parallel, dont wait". That is the go for this build.
- No spec audit is declared: the owner chose to go straight to code for this family of fixes.
- The three units share no file. They build one after another, in the order of their numbers.
- The build dFurnishedOrders also edits `tools/hooks/scratch-guard.js`. The change of unit 1 stays small, and the build that lands
  second reconciles.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 TOOL-aSharpLatch-3

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aSharpLatch-1 — the role gate reads the command a PowerShell assignment runs](spec/2026-12-23-spec-TOOL-aSharpLatch-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aSharpLatch-2 — two renders at one moment write two prompt files](spec/2026-12-23-spec-TOOL-aSharpLatch-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aSharpLatch-3 — a review cannot name an existing bug class as new](spec/2026-12-23-spec-TOOL-aSharpLatch-3.md) | 3 | 2 | CLOSED | rev-2 | 2026-12-23 |
<!-- /gen:build-units -->

Records: 33 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 TOOL-aSharpLatch-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aSharpLatch-1` | no |
| 2 | `TOOL-aSharpLatch-2` | no |
| 3 | `TOOL-aSharpLatch-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-23-prompt-TOOL-aSharpLatch-3-2-builder.md`, `2026-12-23-prompt-TOOL-aSharpLatch-3-1-prompt-writer.md` and 12 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aSharpLatch-1-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-23-build-TOOL-aSharpLatch-3-deviation-3.md`, `2026-12-23-build-TOOL-aSharpLatch-2-deviation-2.md` and 2 more under build/ |
| red-fix | `2026-12-23-build-TOOL-aSharpLatch-1-red-fix-5.md`, `2026-12-23-build-TOOL-aSharpLatch-1-red-fix-4.md` and 3 more under build/ |
| widen | `2026-12-23-build-TOOL-aSharpLatch-3-widen-4.md`, `2026-12-23-build-TOOL-aSharpLatch-3-widen-2.md` and 2 more under build/ |
| logs | `2026-12-23-build-TOOL-aSharpLatch-3-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-aSharpLatch-2-1-acceptance-ledger.md` and 2 more under build/ |
| card ref | `refs/gov/builds/aSharpLatch/card` |
<!-- /gen:build-routes -->
