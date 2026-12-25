---
slug: aLapsedWaiver
opened: 2026-12-25
ids: TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3 TOOL-aLapsedWaiver-4
spec-audit: 2026-12-25
---

# aLapsedWaiver — a commit is judged while it can still be fixed, and no commit needs a waiver

## The problem this build exists to solve

`ROUTED_COMMIT_WAIVED` holds 42 commits (PINNED 2026-12-25). Each was already on the remote default branch when the check
refused it, so nobody could fix it and every later push was blocked until the owner waived it. Some of them could never
have complied: the render check demands a generated file that the red-fix lane forbids.

## Expected improvements

- A commit is refused when it is made, when it is merged and when it is pushed, with no waiver at any of the three.
- A commit on the remote default branch never blocks a later push. It is reported once and kept in one debt file.
- A generated file that equals its fresh render does not count against the red-fix lane, and a hand edit still does.
- A refusal names the way out: make the fix smaller, or open a micro-spec unit.

## Detriments if this is not built

- One bad landing stops every build queued behind it until the owner edits a list by hand.
- The list grows, and each row is a rule that was enforced too late to matter.

## Build-level rules

- The units are built one after the other, in number order.
- The owner declared the spec audit on 2026-12-25, and approves the specs before any code is written.
- The build is attended. It does not merge and does not push: the owner decides the landing.
- `tools/push-main.sh` changes in one message, by the owner's word of 2026-12-25, and hands the remote it chose to the two steps
  that it runs with `HEAD` detached, which the closing review asked for.

## Parked decisions

none

<!-- roster:units -->
| Unit | Tier | Mechanism |
|---|---|---|
| `TOOL-aLapsedWaiver-1` | 2 | what the red-fix limits count: no file count, a fresh generated file left out, an id no spec defines hides no trailer, and a refusal that names the micro-spec |
| `TOOL-aLapsedWaiver-2` | 2 | where a commit is refused: at the commit, at the merge that brings it in, and at the push, for every rule of the check |
| `TOOL-aLapsedWaiver-3` | 2 | what a landed commit costs: a row in the debt file and no refusal, with the waiver key retired and remote CI grading each landing once |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-25 · streams tooling
ids TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3 TOOL-aLapsedWaiver-4

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aLapsedWaiver-1 — the red-fix limits count changed lines, leave a fresh generated file out, and name the way out](spec/2026-12-25-spec-TOOL-aLapsedWaiver-1.md) | 1 | 2 | CLOSED | rev-5 | 2026-12-25 |
| [TOOL-aLapsedWaiver-2 — a commit that breaks a rule is refused when it is made, when it is merged and when it is pushed](spec/2026-12-25-spec-TOOL-aLapsedWaiver-2.md) | 2 | 2 | CLOSED | rev-4 | 2026-12-25 |
| [TOOL-aLapsedWaiver-3 — a landed commit that breaks a rule is filed once in a debt file, and blocks nobody](spec/2026-12-25-spec-TOOL-aLapsedWaiver-3.md) | 3 | 2 | CLOSED | rev-5 | 2026-12-25 |
<!-- /gen:build-units -->

Records: 58 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: TOOL-aLapsedWaiver-1@rev-3 TOOL-aLapsedWaiver-2@rev-2 TOOL-aLapsedWaiver-3@rev-2.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aLapsedWaiver-1` | no |
| 2 | `TOOL-aLapsedWaiver-2` | no |
| 3 | `TOOL-aLapsedWaiver-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-25-prompt-TOOL-aLapsedWaiver-3-7-spec-writer.md`, `2026-12-25-prompt-TOOL-aLapsedWaiver-3-6-builder.md` and 30 more under prompts/ |
| reviews | `2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round2.md`, `2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md` and 2 more under reviews/ |
| deviation | `2026-12-25-build-TOOL-aLapsedWaiver-3-deviation-9.md`, `2026-12-25-build-TOOL-aLapsedWaiver-3-deviation-8.md` and 13 more under build/ |
| widen | `2026-12-25-build-TOOL-aLapsedWaiver-2-widen-4.md`, `2026-12-25-build-TOOL-aLapsedWaiver-2-widen-3.md` and 2 more under build/ |
| research | `2026-12-25-build-TOOL-aLapsedWaiver-1-research-history-replay.md`, `2026-12-25-build-TOOL-aLapsedWaiver-1-history-replay-instruments.md` |
| logs | `2026-12-25-build-TOOL-aLapsedWaiver-1-1-acceptance-ledger.md` |
| open asks | `BACKLOG.md`, 1 open |
| card ref | `refs/gov/builds/aLapsedWaiver/card` |
<!-- /gen:build-routes -->
