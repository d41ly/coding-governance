---
slug: aCountedHours
opened: 2026-12-22
ids: TOOL-aCountedHours-1 TOOL-aCountedHours-2 TOOL-aCountedHours-3 TOOL-aCountedHours-4 TOOL-aCountedHours-5 TOOL-aCountedHours-6 TOOL-aCountedHours-7 TOOL-aCountedHours-8 TOOL-aCountedHours-9 TOOL-aCountedHours-10 TOOL-aCountedHours-11 TOOL-aCountedHours-12 TOOL-aCountedHours-13 TOOL-aCountedHours-14 TOOL-aCountedHours-15 TOOL-aCountedHours-16 TOOL-aCountedHours-17 TOOL-aCountedHours-18 TOOL-aCountedHours-19 TOOL-aCountedHours-20 TOOL-aCountedHours-21 TOOL-aCountedHours-22 TOOL-aCountedHours-23 TOOL-aCountedHours-24 TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-28 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-32 TOOL-aCountedHours-33 TOOL-aCountedHours-34 TOOL-aCountedHours-35 TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39 TOOL-aCountedHours-40 TOOL-aCountedHours-41
---

# aCountedHours — where the hours of two builds went

## The problem this build exists to solve

dWellOiledMachine and dLinkedLibrary took weeks to build and days to land. The owner asked for every
cause, with its cost, its state on main and a proposed fix. This folder holds that research and one ask
per open fix. It also builds the first fix the owner chose, the repair of the prompt writer, in three
attended units and four that repair the review's findings, and then four fixes to how a large build
spends its time. It authorizes no unattended run.

## Expected improvements

- The next large build waits on fewer of its own checks.
- Each open cause has one ask with an observable end.

## Detriments if this is not built

- The next large build pays the same waits again.

## Build-level rules

- Units 25, 26 and 27 change the roles and hooks kits, in that order. Units 29, 30, 31 and 33 then repair what the
  closing review confirmed. They share files, so they build one after another.
- Units 36 to 39 build the four fixes whose concepts were tested on 2026-12-22, in that order: the faster dispatch, the checks on a
  separate copy, the builder's own added files, and two units side by side. The owner opened them on 2026-12-23. They change the
  unattended, run-gates, workflows, roles and memory-tree kits. Every other fix waits for the owner.
- The owner declined a spec audit on 2026-12-22. The closing diff review of units 25 to 31 ran three rounds that day and has ended.
- Units 36 to 39 have a closing review of their own. Its round 1 of 2026-12-23 blocked, with twelve items. Each is repaired as a fix
  pass of the unit it belongs to, with a record and no spec, in the order 38, 37, 39.
  Round 2 of that day judged those repairs and found no blocker and eight items. They are repaired the same way, in the order 38,
  39, 37. Round 3 judged those and found no blocker and three items: two in check 23, which a last fix pass of unit 38 repairs,
  and two bug-class records that the round 2 commit had overwritten, which are restored.
- The full bar of units 36 to 39 went green on 2026-12-23 at commit `30b5be62b5`, on its fourth run. The first three found only
  records, instruction rows and one location probe. The held self-test suites did not run, and they wait for the owner's opt-in.
- Two criteria needed a session opened on the repaired role text: AC10 of TOOL-aCountedHours-26 and AC5 of
  TOOL-aCountedHours-30. Both were watched green on 2026-12-22. The first try of AC5 failed, and deviation 21 of
  TOOL-aCountedHours-30 is its repair, a fix pass with a record and no spec, as the owner ruled that day.
- An ask that opens with OWNER DECISION waits for the owner's ruling before anyone builds it.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 11 unit(s) · node a · opened 2026-12-22 · streams tooling
ids TOOL-aCountedHours-1 TOOL-aCountedHours-2 TOOL-aCountedHours-3 TOOL-aCountedHours-4 TOOL-aCountedHours-5 TOOL-aCountedHours-6 TOOL-aCountedHours-7 TOOL-aCountedHours-8 TOOL-aCountedHours-9 TOOL-aCountedHours-10 TOOL-aCountedHours-11 TOOL-aCountedHours-12 TOOL-aCountedHours-13
ids TOOL-aCountedHours-14 TOOL-aCountedHours-15 TOOL-aCountedHours-16 TOOL-aCountedHours-17 TOOL-aCountedHours-18 TOOL-aCountedHours-19 TOOL-aCountedHours-20 TOOL-aCountedHours-21 TOOL-aCountedHours-22 TOOL-aCountedHours-23 TOOL-aCountedHours-24 TOOL-aCountedHours-25 TOOL-aCountedHours-26
ids TOOL-aCountedHours-27 TOOL-aCountedHours-28 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-32 TOOL-aCountedHours-33 TOOL-aCountedHours-34 TOOL-aCountedHours-35 TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39
ids TOOL-aCountedHours-40 TOOL-aCountedHours-41

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aCountedHours-25 — a direct spawn starts from its marker line and one pointer line](spec/2026-12-22-spec-TOOL-aCountedHours-25.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-aCountedHours-26 — the prompt writer renders the next role's prompt and returns the two lines that start it](spec/2026-12-22-spec-TOOL-aCountedHours-26.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-aCountedHours-27 — the prompt writer orients the prompt: checked entry points, and a stale spec sent back before a builder starts](spec/2026-12-22-spec-TOOL-aCountedHours-27.md) | 3 | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-aCountedHours-29 — the frame command belongs to one caller and one work order](spec/2026-12-22-spec-TOOL-aCountedHours-29.md) | 4 | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-aCountedHours-30 — the drift block reaches the builder's framing alone, and the review's renderer texts and rows are repaired](spec/2026-12-22-spec-TOOL-aCountedHours-30.md) | 5 | 2 | CLOSED | rev-3 | 2026-12-23 |
| [TOOL-aCountedHours-31 — the frame guard reads quotes as the shell does, and walks a quoted word only where something runs it](spec/2026-12-22-spec-TOOL-aCountedHours-31.md) | 6 | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-aCountedHours-33 — the frame guard judges every reading of an unclear comment sign, and a runner counts only where it runs its argument](spec/2026-12-22-spec-TOOL-aCountedHours-33.md) | 7 | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-aCountedHours-36 — the open-pass reader asks a unit's status before it walks the history](spec/2026-12-23-spec-TOOL-aCountedHours-36.md) | 8 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aCountedHours-37 — the pass legs check a finished unit in a copy of its own, and the next unit starts beside them](spec/2026-12-23-spec-TOOL-aCountedHours-37.md) | 9 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aCountedHours-38 — a pass commits a path its unit did not declare, unless another open unit holds it](spec/2026-12-23-spec-TOOL-aCountedHours-38.md) | 10 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aCountedHours-39 — a run starts two units at once where they share no declared file and neither consumes the other](spec/2026-12-23-spec-TOOL-aCountedHours-39.md) | 11 | 2 | CLOSED | rev-2 | 2026-12-23 |
<!-- /gen:build-units -->

Records: 176 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-33 TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39.

Ids whose spec moved past its audited revision: none — 0 of 11 unit id(s) carry a pin.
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
| 8 | `TOOL-aCountedHours-36` | no |
| 9 | `TOOL-aCountedHours-37` | no |
| 10 | `TOOL-aCountedHours-38` | no |
| 11 | `TOOL-aCountedHours-39` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-23-prompt-TOOL-aCountedHours-39-fold.md`, `2026-12-23-prompt-TOOL-aCountedHours-39-9-spec-writer.md` and 68 more under prompts/ |
| reviews | `2026-12-23-review-TOOL-aCountedHours-36-diff-review-round3.md`, `2026-12-23-review-TOOL-aCountedHours-36-diff-review-round2.md` and 4 more under reviews/ |
| deviation | `2026-12-23-build-TOOL-aCountedHours-39-deviation-51.md`, `2026-12-23-build-TOOL-aCountedHours-39-deviation-50.md` and 50 more under build/ |
| red-fix | `2026-12-24-build-TOOL-aCountedHours-38-red-fix-12.md`, `2026-12-24-build-TOOL-aCountedHours-38-red-fix-11.md` and 10 more under build/ |
| widen | `2026-12-23-build-TOOL-aCountedHours-39-widen-18.md`, `2026-12-23-build-TOOL-aCountedHours-39-widen-16.md` and 18 more under build/ |
| research | `2026-12-22-build-TOOL-aCountedHours-36-research-concept-tests.md`, `2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md` |
| logs | `2026-12-23-build-TOOL-aCountedHours-39-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-aCountedHours-38-1-acceptance-ledger.md` and 9 more under build/ |
| open asks | `BACKLOG.md`, 11 open |
| card ref | `refs/gov/builds/aCountedHours/card` |
<!-- /gen:build-routes -->
