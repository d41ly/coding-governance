# Fix pass — aParaphrasedWitness: round 2 of the closing review

**Serves:** journal TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

The report is `memory/builds/aParaphrasedWitness/reviews/2026-12-29-review-TOOL-aParaphrasedWitness-1-diff-review-round2.md`. Repair its items H1, H2, M1, M2, M3 and L1 in one pass carried by `TOOL-aParaphrasedWitness-1`. Two rounds found that each guess
at whether an earlier up finished is wrong in some state, and that the remedy it picks then loses facts. So this pass takes the guess out. It
should leave the program shorter than it found it. The row and its program freeze when they land.

## H1 and H2: one refusal, no verdict on the past

- Delete `check_up_finished` and the two remedies. `remove_stopped_up` decides on bytes alone:
  1. no image, or the predecessor's image with the manifest past its before bytes: return, as now;
  2. the manifest the target's `manifest_path` answer names is the one the image lists, it holds its before bytes, and every other listed path holds
     its before bytes or its after hash: undo and start afresh, as now;
  3. this step's image, every listed path at its after hash: return;
  4. anything else: refuse, exit 1, and write nothing.
- The refusal names the listed files that are at neither state, or the manifest that moved, and the image. It makes no claim about what happened. Its
  one remedy must be safe whether the up finished or was killed at any point, and whether or not the manifest was edited or renamed since. In this order:
  compare each named file with git and put back what is missing that you did not remove yourself, keeping your own edits, and leave a file you renamed
  where it is; run the update again; where it still stops here, add each bullet left in the section with the write command, delete that bullet, and run
  the update once more. Never advise removing the image.
- Follow that remedy literally, by a run, from each state the report gives for H1 and H2, from the state where both meet, and from round 1's
  `reworded`, `halted`, `torn` and `touched`. It must end applied, with every unit and fact kept. Where one state does not, change the words, not
  the number of remedies.

## M1

Keep the down's refusal and infer nothing. Word it, the docstring and the help page for both histories: an up of this step ran and its image is lost,
or a walk stopped, wrote nothing and passed later. For the second, one way out: remove this step's row from `steps` in the receipt and run the
rollback again. Prove it by a run. Correct the help sentence that says the stop happens only where an up did run.

## M2

Take the report's alternative: correct the docstring and the help page to say that a manifest the predecessor's killed up cut short is not seen,
and that `git diff` of the manifest is the check after any kill. Add no code for it.

## M3, L1 and the arm

- Add the cases the items name, those for M2 left out. For H1 and H2 assert the one refusal, nothing written, and that the remedy followed leads out.
- `tools/govkit/selftest.py` spells the kit path `tools` in the `-kit` cases, which the leg `install-prefix (shipped surface)` bans. Use a directory
  name that is no tool root, such as `vendor`; the receipt is what resolves it.
- See each new case red without its guard and green with it, by a direct call over a scratch directory. Write both into the acceptance ledger
  under a heading `## Round 2's repairs`, and correct the lines of `## Round 1's repairs` that name what this pass removes.
- The arm is slow on this node. Keep each fixture as small as its assertion allows, and run single cases while you work.

## Rules

- No byte of `tools/govkit/steps/kickoff_facts_to_overlay.py` or of `tools/govkit/upgrade_steps.py` changes.
- Never run a self-test suite, a gate or the bar. Rerun the spec's five probe cases, AC1, AC7 and AC8 at the end.
- Where a repair departs from what the spec says, write a deviation record of the unit through `build_records.py new deviation`.
- File no ask and edit no spec. Name what you could not repair in your return.
