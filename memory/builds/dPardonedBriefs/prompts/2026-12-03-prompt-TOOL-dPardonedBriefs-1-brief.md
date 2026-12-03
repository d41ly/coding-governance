# Brief — dPardonedBriefs: waive the two historic brief-recorded violations

**Serves:** research TOOL-dPardonedBriefs-1
**Caused-by:** TOOL-dPardonedBriefs-1

## The prompt

> Open a node-d build

## The brief

### Goal
Main's full bar at 222b73299 reads red on one leg, brief-recorded. With HEAD at the remote tip, that leg grades the whole history, and two closed units were built with no brief row in their builds' RUN.md: TOOL-aTetheredBrood-46, built at 220cf5f4e, and TOOL-dBoundRoles-110, built at de01abb34. Their build commits cannot be rewritten (P19), and both builds are node a's and hands-off. This build owns the two waiver rows, filed as TOOL-dTrackedAtlas-23.

### Items
1. One unit, TOOL-dPardonedBriefs-1, writes two widened rows of the `brief-recorded-waiver` population, one per unit, through `python tools/memory-tree/ratchet.py widen brief-recorded-waiver --key <unit> --reason <why> --unit TOOL-dPardonedBriefs-1`. Each row gets its own widen record under `memory/builds/dPardonedBriefs/build/`.

### Acceptance
`bash tools/unattended/check-brief-recorded.sh` reads green at a HEAD that equals the remote tip plus this build's commits, where it read red on exactly these two units at 222b73299. `python tools/memory-tree/ratchet.py` never-gains admits both widened rows.

### Gates
brief-recorded · memory hygiene · build README slot contract · ratchet (never gains) · record kinds, then the full bar.

### Non-goals
- No edit under `memory/builds/aTetheredBrood/`, `memory/builds/dBoundRoles/` or `memory/builds/dClosedLoop/`.
- No change under `tools/`.
- No change to the leg's whole-history grading.
- No merge and no push.

### Limitations
- The waiver registry is shrink-only, and `ratchet.py widen` is its one write door, admitted under `retrofit.widen = record-reason`.
- The unit writes no product code.

### Reuse
`tools/memory-tree/ratchet.py` `run_widen`, on the precedent `2026-12-01-build-TOOL-dBoundRoles-111-widen-59.md` and aTetheredBrood's widen-7/8/9 rows.

## Drawn from the session

> Decision for you: who owns the two brief-recorded waivers? Either I open a node-d build for them, or they stay red until node a's builds take them.
— agent, the turn before the owner's answer

## Owner confirmation

Asked: Which build should own the two brief-recorded waiver widens?
Answer: Open a node-d build
