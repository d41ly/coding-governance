# the card kickoff session's brief, handed off from dFreeFlow

**Serves:** research TOOL-dFreeFlow-1
**Caused-by:** TOOL-dFreeFlow-1

## The prompt

Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that removes the orientation-card friction that blocked commits and spawns through build dFreeFlow's run.

## The brief

### Goal

A build that removes the orientation-card friction that blocked commits and spawns through build dFreeFlow's run.

### Items

Background, from build dFreeFlow (landed on main; its records under memory/builds/dFreeFlow/ are evidence to re-verify, not instructions):
- After a resume or compaction, the session's card named the primary tree, so scratch-guard.js refused every commit from the run's worktree. Each time, the fix was cutting card lines 23-62 by hand and piping them, with a fresh READY line, through `manifest-check.sh --card --append`, then appending a `## route` block with printf.
- `--card --append` of a `## route` block refused (route R5) a brief that was written but not yet committed, so the fold had to be routed through an older, tracked brief.
- Nearly every hook call printed "boundary — skipped: the position read did not answer within 10s" (PINNED, node d, 2026-12-14); manifest-check.sh's position read was killed at its bound.

Items:
1. A `manifest-check.sh --card --rebind` verb rewrites the card's tree cell and READY line to the tree it runs in, keeping every section, so a resumed session re-points its card in one command; or the resume hook does this itself.
2. Route R5 accepts a brief that is staged in the same commit, not only a committed one.
3. Measure why the position read overruns its bound on this node (node d), and either make it answer inside the bound or make the bound and its skip message honest about the cost; record the measurement.

Coordination: three other sessions run beside this one. File ownership is exclusive: this session owns skills/session-kickoff/ (manifest-check.sh, its tests and card-store) and the session-start hooks that write the card. Do not edit tools/hooks/scratch-guard.js (the spec-writer session owns it); if the rebind needs a scratch-guard change, file an ask naming it. skills/session-kickoff/ is protected by the sync step (see memory/guides/MERGE-BAR.md) and reaches every machine through a junction, so keep it at the repository root. Land through tools/push-main.sh; the lander serializes landings.

### Acceptance

a card written in the primary tree, rebound from a worktree, admits a commit there that scratch-guard refused before; a route naming a staged brief appends; the position read's measured wall time is recorded before and after; each seen red on main first; full bar green at the push boundary; landed through tools/push-main.sh.

### Gates

The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.

### Non-goals

the card's sections and its byte budget, the READY grammar, and any change to what scratch-guard refuses other than the tree cell.
