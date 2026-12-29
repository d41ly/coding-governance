---
slug: aFullMint
opened: 2026-12-29
ids: KICK-aFullMint-2 KICK-aFullMint-3 KICK-aFullMint-4 KICK-aFullMint-5 TOOL-aFullMint-1 TOOL-aFullMint-6 TOOL-aFullMint-7
authorized-by: prompt
caused-by: 102f83e0-803f-41f9-8eac-d8d11bb0c359
---

# aFullMint — a landing's version step owes nothing when it ends

## The problem this build exists to solve

The lander writes the kit versions a landing owes, and that writing can fail the landing's own merge bar in two ways. A
version marker of one kit can sit in a file another kit ships, so raising the first kit changes the second kit's bytes and
leaves the second unraised. And a marker can sit in a file the kickoff manifest watches, so the manifest check asks for an
audit of a change that holds nothing to audit. On 2026-12-28 both happened in one landing and cost a second bar of about
35 minutes and two repairs by hand.

## Expected improvements

- One version step raises every kit the landing owes, those its own writes moved included, and each kit once.
- The kickoff manifest check asks for no audit where a watched file moved its version markers and nothing else.
- A watched file whose content moved still fails that check.

## Detriments if this is not built

- Every landing that raises the hooks kit or the memory tree kit can spend a bar on a red it made itself.
- Each such red is repaired by hand, in the one part of a landing that exists so nobody writes a version by hand.

## Build-level rules

- No spec audit is declared for this build.
- Both landing paths are checked: the attended one, and `--prepare` with `--land`.
- Every new test is seen red on the code before the fix.
- No slow suite runs without the owner's typed opt-in; one that is owed is named at the wrap-up.
- Every trial runs in a scratch worktree or clone and pushes nothing.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aFullMint-1` | one `mint` run raises every kit its own writes moved, each kit once, and ends when none is owed |
| 2 | `KICK-aFullMint-2` | the kickoff manifest's drift check owes no audit for a change that moved version markers alone |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node a · opened 2026-12-29 · streams kickoff+tooling
ids KICK-aFullMint-2 KICK-aFullMint-3 KICK-aFullMint-4 KICK-aFullMint-5 TOOL-aFullMint-1 TOOL-aFullMint-6 TOOL-aFullMint-7

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [KICK-aFullMint-2 — a change that moved version markers alone owes no manifest audit](spec/2026-12-29-spec-KICK-aFullMint-2.md) | 1 | 2 | CLOSED | rev-4 | 2026-12-29 |
| [TOOL-aFullMint-1 — one `mint` run raises every kit its own writes moved](spec/2026-12-29-spec-TOOL-aFullMint-1.md) | 1 | 2 | CLOSED | rev-1 | 2026-12-29 |
<!-- /gen:build-units -->

Records: 53 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: KICK-aFullMint-2 TOOL-aFullMint-1.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `KICK-aFullMint-2`, `TOOL-aFullMint-1` | no |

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
| briefs | `2026-12-29-prompt-TOOL-aFullMint-1-unit-brief.md`, `2026-12-29-prompt-TOOL-aFullMint-1-brief.md` and 18 more under prompts/ |
| reviews | `2026-12-29-review-KICK-aFullMint-2-diff-review-round2.md` (CLEAN WITH FIXES), `2026-12-29-review-KICK-aFullMint-2-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-29-build-KICK-aFullMint-2-deviation-9.md`, `2026-12-29-build-KICK-aFullMint-2-deviation-8.md` and 7 more under build/ |
| red-fix | `2026-12-29-build-TOOL-aFullMint-1-red-fix-4.md`, `2026-12-29-build-TOOL-aFullMint-1-red-fix-3.md` and 2 more under build/ |
| widen | `2026-12-29-build-KICK-aFullMint-2-widen-4.md`, `2026-12-29-build-KICK-aFullMint-2-widen-3.md` and 2 more under build/ |
| leg-tail | `2026-12-29-build-TOOL-aFullMint-1-leg-tail-3.md`, `2026-12-29-build-TOOL-aFullMint-1-leg-tail-2.md` and 1 more under build/ |
| flake | `2026-12-29-build-TOOL-aFullMint-1-flake-3.md`, `2026-12-29-build-TOOL-aFullMint-1-flake-2.md` and 1 more under build/ |
| research | `2026-12-29-build-KICK-aFullMint-2-stamp-by-value.py`, `2026-12-29-build-KICK-aFullMint-2-stamp-by-value.md` and 1 more under build/ |
| logs | `2026-12-29-build-TOOL-aFullMint-1-1-acceptance-ledger.md`, `2026-12-29-build-KICK-aFullMint-2-runlog-4e64797f.md` and 3 more under build/ |
| open asks | `BACKLOG.md`, 4 open |
| card ref | `refs/gov/builds/aFullMint/card` |
<!-- /gen:build-routes -->
