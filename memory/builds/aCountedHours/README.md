---
slug: aCountedHours
opened: 2026-12-22
ids: TOOL-aCountedHours-1 TOOL-aCountedHours-2 TOOL-aCountedHours-3 TOOL-aCountedHours-4 TOOL-aCountedHours-5 TOOL-aCountedHours-6 TOOL-aCountedHours-7 TOOL-aCountedHours-8 TOOL-aCountedHours-9 TOOL-aCountedHours-10 TOOL-aCountedHours-11 TOOL-aCountedHours-12 TOOL-aCountedHours-13 TOOL-aCountedHours-14 TOOL-aCountedHours-15 TOOL-aCountedHours-16 TOOL-aCountedHours-17 TOOL-aCountedHours-18 TOOL-aCountedHours-19 TOOL-aCountedHours-20 TOOL-aCountedHours-21 TOOL-aCountedHours-22 TOOL-aCountedHours-23 TOOL-aCountedHours-24 TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-28 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-32 TOOL-aCountedHours-33
---

# aCountedHours — where the hours of two builds went

## The problem this build exists to solve

dWellOiledMachine and dLinkedLibrary took weeks to build and days to land. The owner asked for every
cause, with its cost, its state on main and a proposed fix. This folder holds that research and one ask
per open fix. It also builds the first fix the owner chose, the repair of the prompt writer, in three
attended units and four that repair the review's findings. It authorizes no unattended run.

## Expected improvements

- The next large build waits on fewer of its own checks.
- Each open cause has one ask with an observable end.

## Detriments if this is not built

- The next large build pays the same waits again.

## Build-level rules

- Units 25, 26 and 27 change the roles and hooks kits, in that order. Units 29, 30, 31 and 33 then repair what the
  closing review confirmed. No other unit changes them. They share files, so they build one after another. Every other fix waits for a build the owner opens.
- The owner declined a spec audit on 2026-12-22. The closing diff review is owed.
- An ask that opens with OWNER DECISION waits for the owner's ruling before anyone builds it.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 7 unit(s) · node a · opened 2026-12-22 · streams tooling
ids TOOL-aCountedHours-1 TOOL-aCountedHours-2 TOOL-aCountedHours-3 TOOL-aCountedHours-4 TOOL-aCountedHours-5 TOOL-aCountedHours-6 TOOL-aCountedHours-7 TOOL-aCountedHours-8 TOOL-aCountedHours-9 TOOL-aCountedHours-10 TOOL-aCountedHours-11 TOOL-aCountedHours-12 TOOL-aCountedHours-13
ids TOOL-aCountedHours-14 TOOL-aCountedHours-15 TOOL-aCountedHours-16 TOOL-aCountedHours-17 TOOL-aCountedHours-18 TOOL-aCountedHours-19 TOOL-aCountedHours-20 TOOL-aCountedHours-21 TOOL-aCountedHours-22 TOOL-aCountedHours-23 TOOL-aCountedHours-24 TOOL-aCountedHours-25 TOOL-aCountedHours-26
ids TOOL-aCountedHours-27 TOOL-aCountedHours-28 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-32 TOOL-aCountedHours-33

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aCountedHours-25 — a direct spawn starts from its marker line and one pointer line](spec/2026-12-22-spec-TOOL-aCountedHours-25.md) | 1 | 2 | CLOSED | rev-1 | 2026-12-22 |
| [TOOL-aCountedHours-26 — the prompt writer renders the next role's prompt and returns the two lines that start it](spec/2026-12-22-spec-TOOL-aCountedHours-26.md) | 2 | 2 | CLOSED | rev-1 | 2026-12-22 |
| [TOOL-aCountedHours-27 — the prompt writer orients the prompt: checked entry points, and a stale spec sent back before a builder starts](spec/2026-12-22-spec-TOOL-aCountedHours-27.md) | 3 | 2 | CLOSED | rev-1 | 2026-12-22 |
| [TOOL-aCountedHours-29 — the frame command belongs to one caller and one work order](spec/2026-12-22-spec-TOOL-aCountedHours-29.md) | 4 | 2 | CLOSED | rev-1 | 2026-12-22 |
| [TOOL-aCountedHours-30 — the drift block reaches the builder's framing alone, and the review's renderer texts and rows are repaired](spec/2026-12-22-spec-TOOL-aCountedHours-30.md) | 5 | 2 | CLOSED | rev-1 | 2026-12-22 |
| [TOOL-aCountedHours-31 — the frame guard reads quotes as the shell does, and walks a quoted word only where something runs it](spec/2026-12-22-spec-TOOL-aCountedHours-31.md) | 6 | 2 | CLOSED | rev-1 | 2026-12-22 |
| [TOOL-aCountedHours-33 — the frame guard judges every reading of an unclear comment sign, and a runner counts only where it runs its argument](spec/2026-12-22-spec-TOOL-aCountedHours-33.md) | 7 | 2 | INPROGRESS | rev-1 | 2026-12-22 |
<!-- /gen:build-units -->

Records: 67 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-33.

Ids whose spec moved past its audited revision: none — 0 of 7 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aCountedHours-25` | no |
| 2 | `TOOL-aCountedHours-26` | no |
| 3 | `TOOL-aCountedHours-27` | no |
| 4 | `TOOL-aCountedHours-29` | no |
| 5 | `TOOL-aCountedHours-30` | no |
| 6 | `TOOL-aCountedHours-31` | no |
| 7 | `TOOL-aCountedHours-33` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-22-prompt-TOOL-aCountedHours-33-brief.md`, `2026-12-22-prompt-TOOL-aCountedHours-31-brief.md` and 28 more under prompts/ |
| reviews | `2026-12-22-review-TOOL-aCountedHours-31-diff-review-round3.md` (CLEAN WITH FIXES), `2026-12-22-review-TOOL-aCountedHours-29-diff-review-round2.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| deviation | `2026-12-22-build-TOOL-aCountedHours-31-deviation-19.md`, `2026-12-22-build-TOOL-aCountedHours-31-deviation-18.md` and 17 more under build/ |
| widen | `2026-12-22-build-TOOL-aCountedHours-31-widen-7.md`, `2026-12-22-build-TOOL-aCountedHours-30-widen-6.md` and 5 more under build/ |
| research | `2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md` |
| logs | `2026-12-22-build-TOOL-aCountedHours-31-1-acceptance-ledger.md`, `2026-12-22-build-TOOL-aCountedHours-30-1-acceptance-ledger.md` and 4 more under build/ |
| open asks | `BACKLOG.md`, 25 open |
| card ref | `refs/gov/builds/aCountedHours/card` |
<!-- /gen:build-routes -->
