# cFencedWalk — what the port onto dcfa9270 observed, and what it owes

**Serves:** journal TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8
**Caused-by:** TOOL-cFencedWalk-1

The 2026-10-14 ledger beside this one describes the old branch, which main never received. This one
describes the port, commits `14bfdee1` to `e35f4df7`, on node c. Every observation below is a scratch
repository driven by hand over the ported scripts. No self-test suite ran: the arms are in held suites,
which wait for the owner's `slow suites:` line.

## Observed

- `TOOL-cFencedWalk-1`: an ignored file's red reads ENVIRONMENT, passes under `own-only` and writes the
  inherited-green stamp; a committed red reads OWN; a dirty tracked tree reads OWN; `every-red` blocks
  both; a cached green at R takes the control; a leg that passes only on a detached HEAD stays OWN.
- `TOOL-cFencedWalk-2`: with the knob unset, a declared bar runs, green and red, and the push names it.
  An absent declaration and one naming the runner keep the runner; an untracked script is refused.
  Post-merge chooses the same bar.
- `TOOL-cFencedWalk-3`: the scaffold seeded `.claude/worktrees/x/notes.md` before the change and only
  `notes.md` after it.
- `TOOL-cFencedWalk-7`: a conf line that would touch a sentinel is refused and leaves none; the 17-line
  corpus and the byte-parity check pass; post-merge refuses the exported, unquoted and sourcing shapes
  and reads a commented one; with the runner unresolved the push is refused.
- `TOOL-cFencedWalk-8`: the hold line and the `gates-inherited` fact are byte-unchanged with no
  ENVIRONMENT leg and name the legs with one; the attribution prints the control's cost.

## Where the port differs from the reviewed branch

- The verdict joins main's `verdict.blocks` table as a row, where the old branch extended a list.
- The control runs on L's own branch, not detached: a leg that passes on any detached HEAD would
  otherwise clear its own red, which main's `TOOL-dEarlyRed-9` arm plants.
- A cached green at R takes the control as well; main's cache arrived after the old branch.

## Owed before landing

- `pre-push.test.sh`, `pre_push_bar_selftest.py`, `run-gates.test.sh`, `run-gates.evidence.test.sh`,
  `unattended.test.sh` and `check-memory-hygiene.test.sh`, with the arms this build adds.
- A closing review of the port's own differences; round 1 read the old branch.
- The owner's word for the merge and for the push.
