---
slug: dReboundCard
opened: 2026-12-14
ids: KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 KICK-dReboundCard-5 KICK-dReboundCard-6 KICK-dReboundCard-7 KICK-dReboundCard-8 TOOL-dReboundCard-1 TOOL-dReboundCard-2 TOOL-dReboundCard-3 TOOL-dReboundCard-4 TOOL-dReboundCard-5 TOOL-dReboundCard-6 TOOL-dReboundCard-7 TOOL-dReboundCard-8 TOOL-dReboundCard-9 TOOL-dReboundCard-10
authorized-by: prompt
---

# dReboundCard — a session's card names the tree it works in, a route takes a staged brief, and the item boundary's bound fits its cost

## The problem this build exists to solve

Through dFreeFlow's run the session card named the primary tree while the run worked in a worktree, so
scratch-guard refused every commit until card lines were cut and re-appended by hand. Route R5 refused
a brief that was written but not committed. The item boundary's position read was killed at its 10 s (DERIVED)
bound on node d and printed a skip line on nearly every hook call. The owner's prompt and the brief
are recorded under `prompts/`.

## Expected improvements

- A session started or resumed in a worktree gets a card that names that worktree.
- One `--card --rebind` re-points a card to the tree it runs in, keeping every section.
- An untracked brief's refusal names the staging that admits it.
- The item boundary answers on node d instead of being killed.

## Detriments if this is not built

- Every resumed or re-homed run repeats a hand edit of its card before it can commit.
- The boundary's pointers stay unwritten on node d, and its skip line stays noise.

## Build-level rules

- Files: `skills/session-kickoff/`, `help/orientation-card.md`, and the generated or re-stamped files they
  owe: `memory/guides/SESSION-KICKOFF.md`'s `last-audit` and `memory/map/generated/`. `tools/hooks/scratch-guard.js`
  and `tools/unattended/` belong to sibling sessions: a need there is an ask, never an edit.
- Every unit edits `manifest-check.sh`, so the units build in order, one at a time.
- Classification at BASE (M2): units 1 to 4 MISSING, specced in order 1, 2, 3, 4; READY after the spec pass.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `KICK-dReboundCard-1` | the startup card's tree cell names the tree the hook payload's cwd resolves to, not the hook's own cwd |
| 2 | `KICK-dReboundCard-2` | `--card --rebind`: the stored card's tree cell and READY line re-pointed to the tree the verb runs in |
| 3 | `KICK-dReboundCard-3` | route R5 names the staging remedy for an untracked brief, and an arm pins that a staged one appends |
| 4 | `KICK-dReboundCard-4` | the item boundary's own bound, sized from a recorded measurement, and a skip line naming what the read runs |
| 5 | `KICK-dReboundCard-5` | the closing review's seven mediums and one low, batched: the R5 remedy guarded by its own checks, the tree cell's GIT_DIR, the suite floor, the missing arms and the usage line |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 5 unit(s) · node d · opened 2026-12-14 · streams kickoff+tooling
ids KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 KICK-dReboundCard-5 KICK-dReboundCard-6 KICK-dReboundCard-7 KICK-dReboundCard-8 TOOL-dReboundCard-1 TOOL-dReboundCard-2 TOOL-dReboundCard-3 TOOL-dReboundCard-4 TOOL-dReboundCard-5 TOOL-dReboundCard-6
ids TOOL-dReboundCard-7 TOOL-dReboundCard-8 TOOL-dReboundCard-9 TOOL-dReboundCard-10

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [KICK-dReboundCard-1 — the startup card's tree cell names the tree the hook payload's cwd resolves to](spec/2026-12-14-spec-KICK-dReboundCard-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-19 |
| [KICK-dReboundCard-2 — `--card --rebind` re-points a stored card's tree cell and READY line to the tree the verb runs in](spec/2026-12-14-spec-KICK-dReboundCard-2.md) | 2 | 2 | CLOSED | rev-2 | 2026-12-19 |
| [KICK-dReboundCard-3 — route R5 names the staging remedy for an untracked brief, and an arm pins that a staged one appends](spec/2026-12-14-spec-KICK-dReboundCard-3.md) | 3 | 2 | CLOSED | rev-2 | 2026-12-19 |
| [KICK-dReboundCard-4 — the item boundary's own bound, sized from a recorded measurement, and a skip line naming what the read runs](spec/2026-12-14-spec-KICK-dReboundCard-4.md) | 4 | 2 | CLOSED | rev-3 | 2026-12-19 |
| [KICK-dReboundCard-5 — the closing review's seven mediums and one low, batched: the R5 remedy guarded by its own checks, the tree cell's GIT_DIR, the suite floor, the missing arms and the usage line](spec/2026-12-14-spec-KICK-dReboundCard-5.md) | 5 | 2 | CLOSED | rev-2 | 2026-12-19 |
<!-- /gen:build-units -->

Records: 72 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 KICK-dReboundCard-5.

Ids whose spec moved past its audited revision: none — 0 of 5 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `KICK-dReboundCard-1` | no |
| 2 | `KICK-dReboundCard-2` | no |
| 3 | `KICK-dReboundCard-3` | no |
| 4 | `KICK-dReboundCard-4` | no |
| 5 | `KICK-dReboundCard-5` | no |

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
| briefs | `2026-12-19-prompt-KICK-dReboundCard-5-fold.md`, `2026-12-19-prompt-KICK-dReboundCard-5-2-spec-writer.md` and 32 more under prompts/ |
| reviews | `2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-14-build-KICK-dReboundCard-5-deviation-9.md`, `2026-12-14-build-KICK-dReboundCard-5-deviation-11.md` and 9 more under build/ |
| red-fix | `2026-12-15-build-KICK-dReboundCard-5-red-fix-3.md`, `2026-12-14-build-KICK-dReboundCard-2-red-fix-2.md` and 1 more under build/ |
| disposition | `2026-12-14-build-KICK-dReboundCard-1-disposition-1.md` |
| widen | `2026-12-15-build-KICK-dReboundCard-5-widen-4.md`, `2026-12-15-build-KICK-dReboundCard-5-widen-3.md` and 2 more under build/ |
| leg-tail | `2026-12-15-build-KICK-dReboundCard-1-leg-tail-8.md`, `2026-12-15-build-KICK-dReboundCard-1-leg-tail-7.md` and 6 more under build/ |
| flake | `2026-12-20-build-KICK-dReboundCard-1-flake-3.md`, `2026-12-19-build-KICK-dReboundCard-1-flake-2.md` and 1 more under build/ |
| research | `2026-12-19-build-KICK-dReboundCard-2-reuse-scout.md`, `2026-12-14-build-KICK-dReboundCard-4-boundary-measurement.md` |
| logs | `2026-12-14-build-KICK-dReboundCard-5-1-acceptance-ledger.md`, `2026-12-14-build-KICK-dReboundCard-4-1-acceptance-ledger.md` and 3 more under build/ |
| open asks | `BACKLOG.md`, 13 open |
| card ref | `refs/gov/builds/dReboundCard/card` |
<!-- /gen:build-routes -->
