---
slug: dReboundCard
opened: 2026-12-14
ids: KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 TOOL-dReboundCard-1 TOOL-dReboundCard-2 TOOL-dReboundCard-3 TOOL-dReboundCard-4
authorized-by: prompt
status: OPEN
---

# dReboundCard — a session's card names the tree it works in, a route takes a staged brief, and the item boundary's bound fits its cost

## The problem this build exists to solve

Through dFreeFlow's run the session card named the primary tree while the run worked in a worktree, so
scratch-guard refused every commit until card lines were cut and re-appended by hand. Route R5 refused
a brief that was written but not committed. The item boundary's position read was killed at its 10 s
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

- Files: `skills/session-kickoff/` and `help/orientation-card.md` only. `tools/hooks/scratch-guard.js`
  and `tools/unattended/` belong to sibling sessions: a need there is an ask, never an edit.
- Every unit edits `manifest-check.sh`, so the units build in order, one at a time.
- Classification at BASE (M2): units 1 to 4 MISSING, specced in order 1, 2, 3, 4.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `KICK-dReboundCard-1` | the startup card's tree cell names the tree the hook payload's cwd resolves to, not the hook's own cwd |
| 2 | `KICK-dReboundCard-2` | `--card --rebind`: the stored card's tree cell and READY line re-pointed to the tree the verb runs in |
| 3 | `KICK-dReboundCard-3` | route R5 names the staging remedy for an untracked brief, and an arm pins that a staged one appends |
| 4 | `KICK-dReboundCard-4` | the item boundary's own bound, sized from a recorded measurement, and a skip line naming what the read runs |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-14 · streams kickoff+tooling
ids KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4 TOOL-dReboundCard-1 TOOL-dReboundCard-2 TOOL-dReboundCard-3 TOOL-dReboundCard-4

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 7 bound to this build, across 2 record folder(s).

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
| run state | `RUN.md` |
| briefs | `2026-12-14-prompt-KICK-dReboundCard-1-spec-brief.md`, `2026-12-14-prompt-KICK-dReboundCard-1-brief.md` and 4 more under prompts/ |
| disposition | `2026-12-14-build-KICK-dReboundCard-1-disposition-1.md` |
| open asks | `BACKLOG.md`, 4 open |
| card ref | `refs/gov/builds/dReboundCard/card` |
<!-- /gen:build-routes -->
