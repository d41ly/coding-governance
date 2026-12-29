# Fix pass — aParaphrasedWitness: round 1 of the closing review

**Serves:** journal TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

The report is `memory/builds/aParaphrasedWitness/reviews/2026-12-29-review-TOOL-aParaphrasedWitness-1-diff-review-round1.md`. Repair its items H1, H2, M1, M2, M3, M4 and L1 in one pass carried by
`TOOL-aParaphrasedWitness-1`. M5 is repaired already. Read each item whole, with its row in the appendix: its `Fix` is the one a skeptic judged. The row and its
program freeze when they land, so what this pass leaves wrong costs a `-3`.

## H1, H2 and L1: one function

Fold them as the report's table under "Folding H1, H2 and L1 together" says, L1 included: one function decides what the up does with the
before-image it finds, whichever id holds it.

- Every listed path at its before bytes or its after hash, and the manifest at its before bytes: put the other paths back, remove the image, and
  let the predecessor's up start fresh at the `-2` id. Nothing is then taken over under the old hashes.
- A path at neither state, where the table refuses: raise `pre.Refusal` naming the path, the image and the remedy, and write nothing. The remedy
  differs: an edited finished up wants the fact added with the write command and the bullet deleted; a torn or edited file after a killed up wants
  that file restored from the image or from git first. Say which applies, and never advise removing the image alone.
- The predecessor's image with the manifest past its before bytes: left alone, as now.
- A kill at any point of the new function must leave a state the next run converges from or refuses, never one it reads as authored. Write
  through a temporary file and a rename where a torn write would be read back, and say in the docstring which kills refuse.
- Leave no name that no longer says what the function does.

## M1

Correct the docstring only: `step-rows-frozen` does not hold the predecessor's program once its row is retired, and an edit of it changes this
step. The wider freeze is the ask `TOOL-aParaphrasedWitness-3`, a build of its own.

## M2

Take the skeptic's correction, both halves: `reverted = "down-exit"` on the `-2` row, and a `cmd_down` of the program's own with the three answers the
report gives. Read the receipt through the step reader's own functions. A receipt that is absent or does not parse is no evidence that this step
ran its up: say what the down answers there, and why.

## M3, M4 and the arms

- Add every case the seven items name under `Left-shift gate` to `check_kickoff_facts_moved`, and keep its six.
- See each new case red without its guard and green with it, by calling the arm directly over a scratch directory. Write both into the acceptance
  ledger under a heading `## Round 1's repairs`, one line per case with the break that reds it.
- `help/upgrade-steps.md`: qualify the sentences on a killed old up, on a rollback after a stopped walk, and on an up that refuses.

## Rules

- No byte of `tools/govkit/steps/kickoff_facts_to_overlay.py` or of `tools/govkit/upgrade_steps.py` changes.
- Never run a self-test suite, a gate or the bar. Rerun the spec's five probe cases and AC1, AC7 and AC8 at the end, since the program moved.
- Where a repair departs from what the spec says, write a deviation record of the unit through the memory-tree kit's `build_records.py new deviation`.
- File no ask and edit no spec. Name what you could not repair in your return.
