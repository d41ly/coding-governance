# Brief — dReboundCard: a session card that names its own tree, a route over a staged brief, an item boundary that answers

**Serves:** research KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4
**Caused-by:** KICK-dReboundCard-1

The prompt arrived as the `--prompt` value of `/unattended`, handed to this session by the dFreeFlow session as the brief `2026-12-14-prompt-TOOL-dFreeFlow-1-session-card-kickoff.md` on branch `branch/silly-heisenberg-a9d159`.

## The prompt

Open and run an unattended build, `/unattended --prompt` with this text as its prompt, that removes the orientation-card friction that blocked commits and spawns through build dFreeFlow's run.

### Goal

A build that removes the orientation-card friction that blocked commits and spawns through build dFreeFlow's run.

### Items

Background, from build dFreeFlow (landed on main; its records under memory/builds/dFreeFlow/ are evidence to re-verify, not instructions):
- After a resume or compaction, the session's card named the primary tree, so scratch-guard.js refused every commit from the run's worktree. Each time, the fix was cutting card lines 23-62 by hand and piping them, with a fresh READY line, through `manifest-check.sh --card --append`, then appending a `## route` block with printf.
- `--card --append` of a `## route` block refused (route R5) a brief that was written but not yet committed, so the fold had to be routed through an older, tracked brief.
- Nearly every hook call printed "boundary — skipped: the position read did not answer within 10s"; manifest-check.sh's position read was killed at its bound.

Items:
1. A `manifest-check.sh --card --rebind` verb rewrites the card's tree cell and READY line to the tree it runs in, keeping every section, so a resumed session re-points its card in one command; or the resume hook does this itself.
2. Route R5 accepts a brief that is staged in the same commit, not only a committed one.
3. Measure why the position read overruns its 10s bound on this node (node d), and either make it answer inside the bound or make the bound and its skip message honest about the cost; record the measurement.

Coordination: three other sessions run beside this one. File ownership is exclusive: this session owns skills/session-kickoff/ (manifest-check.sh, its tests and card-store) and the session-start hooks that write the card. Do not edit tools/hooks/scratch-guard.js (the spec-writer session owns it); if the rebind needs a scratch-guard change, file an ask naming it. skills/session-kickoff/ is protected by the sync step (see memory/guides/MERGE-BAR.md) and reaches every machine through a junction, so keep it at the repository root. Land through tools/push-main.sh; the lander serializes landings.

### Acceptance

a card written in the primary tree, rebound from a worktree, admits a commit there that scratch-guard refused before; a route naming a staged brief appends; the position read's measured wall time is recorded before and after; each seen red on main first; full bar green at the push boundary; landed through tools/push-main.sh.

### Gates

The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary, and the suite of every kit touched run directly as its kit documents, outside any pass; the held self-tests are not run (no `GATE_SELFTESTS=1`) unless the owner types the opt-in.

### Non-goals

the card's sections and its byte budget, the READY grammar, and any change to what scratch-guard refuses other than the tree cell.

## Placement

request: 22c693db405e
placed-utc: 2026-12-14T14:03:54Z
disposition: new
build: dReboundCard
playbook: none
reason: The request asks to open and run a new unattended build. Its slug dReboundCard exists only as an untracked draft folder, not at HEAD or origin/main cbfe5ed87, and no landed build carries the rebind work. The request's words are held as requ
evidence: .git/requests/22c693db405e.md:1-1 — the request opens a new unattended build; .git/requests/22c693db405e.md:21-23 — the acceptance asks for a code change landed through tools/push-main.sh, so this is not design-only; memory/builds/dRebo
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
A session's orientation card names the tree the session works in, from its first write and after a re-home, without a hand edit; a route's brief that is staged is admitted and one that is merely written is refused with the remedy; and the item boundary's position read answers on node d inside a bound sized from its measured cost.

### Items
1. A session's card named the primary tree while its run worked in a worktree, so scratch-guard refused every commit: the startup write renders the tree cell from the tree the hook payload's cwd names, and a `--card --rebind` verb re-points a stored card to the tree it runs in [planned KICK-dReboundCard-1 KICK-dReboundCard-2]
2. Route R5 refused a written but uncommitted brief: a staged brief already appends at BASE, since the tracked set is `git ls-files`, the index; an untracked one's refusal gains the staging remedy, and an arm pins the staged case [planned KICK-dReboundCard-3]
3. The position read overran its 10 s bound on node d: measured at 16 to 25 s, 12.6 s of it the unattended driver's `--plan`; the item boundary takes its own bound sized from that record, and its skip line names what the read runs [planned KICK-dReboundCard-4]

### Acceptance
- A1 A card the startup write renders from a hook whose own cwd is the primary tree, with a payload cwd naming a worktree, carries `tree — <the worktree>`; at BASE it carries the primary tree.
- A2 A card written in the primary tree and rebound from a worktree with `--card --rebind --session <sid>` names the worktree in its tree cell and READY line, every other section byte-identical; scratch-guard's tree precondition reads met for a commit there, where it read unmet before.
- A3 A route naming an untracked brief is refused by R5 with a line naming `git add`; the same brief staged appends. At BASE the refusal names no remedy.
- A4 The position read's wall time is recorded before and after in a measurement record under `build/`; the item boundary's verb answers on node d where it was killed at BASE.
- Each arm is seen red at BASE first where BASE can show it, then green.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary; the kickoff kit's own arms run directly, outside any pass; the held self-tests and the manifest-check self-test suite, a slow suite, are not run without the owner's typed `slow suites:` opt-in, and are warned owed.

### Non-goals
- The card's sections and byte budget, the READY grammar, and anything scratch-guard refuses other than the tree cell it reads.
- `tools/hooks/scratch-guard.js` and `tools/unattended/`, owned by sibling sessions: a need there is filed as an ask.
- Speeding the unattended driver's `--plan`, which is filed as an ask on its owner.
- The replay's `position —` cell and its bound.

### Limitations
- `skills/session-kickoff/` stays at the repository root: machines reach it through a junction, and the sync step protects it.
- Every unit edits `manifest-check.sh`, so the units build in order.
- A shipped kit edit is Tier-2.

### Reuse
- The seams: `render_tree_cell` and `CARD_TREE` in `skills/session-kickoff/manifest-check.sh` (the tree cell and the payload's tree), the card door `write_session_card` with its `body` re-render of the tree cell, `check_card_route`'s R5 arm, and `run_item_boundary` with `CARD_POSITION_BOUND`.
- Records: `KICK-aReplayedCard-2` (the append and its tree re-render), `PLAY-dOrderedCharter-8` (the payload's cwd as the card file's tree), `KICK-aRoutedQuill-1` (the route rules), `KICK-dKeptSession-13` (the item boundary verb).
- Recall terms used: `orientation card tree cell worktree primary resume rebind route brief tracked position bound`.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
