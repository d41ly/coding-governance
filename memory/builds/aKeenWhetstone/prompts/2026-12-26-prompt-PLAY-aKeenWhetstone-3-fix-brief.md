# Fix brief — PLAY-aKeenWhetstone-3: the closing review's thirteen items, in one pass

**Serves:** research PLAY-aKeenWhetstone-3
**Caused-by:** PLAY-aKeenWhetstone-3

The findings are in `memory/builds/aKeenWhetstone/reviews/2026-12-26-review-PLAY-aKeenWhetstone-1-diff-review-round1.md`,
items H1 to H3, M1 to M7 and L1 to L3. Read each item whole; its Fix text is what this pass does, except where this
brief says otherwise. All thirteen are repaired here. None is a blocker.

## What stays frozen

The ten raw files, the committed score, the verdicts, the losing conditions, the recommendation rule and unit 2's two
instruments. The recommendation is still made by the rule the spec fixed before the results: plan B by the tie keys.
What changes is how plainly the record says what that rests on.

## One new instrument, so that no figure is typed

H1, H2, M2, M4, M6 and M7 need figures that no raw file holds. A small read-only script under `build/`,
`2026-12-26-build-PLAY-aKeenWhetstone-3-14-sensitivity.py`, derives them from the committed raw files, and from git for
M4 alone, and its output is committed as `2026-12-26-build-PLAY-aKeenWhetstone-3-15-sensitivity.json` with the two
binding lines. The comparison cites it under the tag `sensitivity`, and the checker reads it as it reads the others.
It holds, each with its inputs: yield and both scores without the files the judge's own gate pattern matches (H1); both
scores at the arms' tokens for each agent turn and for each file read (H2); touches looked at in the end (M2); the
flights and looks whose last pass is a closing-review fix (M4); both scores at the arm's yield for each session (M6);
plan B's and plan D's added share at their arm's session time, and the turn time at which L3 would be met (M7).
Where a figure comes out unlike the review's, the script's stands, and the return says so.

## The comparison

- Section 1 leads with what an owner needs first: the order is not settled, the fixed rule picks plan B, and at the
  token costs the trial measured plan D leads on both figures. Then what both plans share, since it is the firmest
  result: improve at the end of a build and land with it. It stays within ten lines, short sentences, no jargon.
- H1 and H2 pull in opposite directions. Say both beside each other and do not call the order settled by either.
- Section 4 marks each `check_policy.py` row as an edit to a gate, names the four files, says that no arm made a commit
  on `tools/memory-tree/tree_lib.py`, and says for each proven commit which parts of the proof were read.
- Section 6 says which steps serve plan D as well as plan B, if they do.
- M3: the judge's rule stays as it is for this trial. Section 8 states the gap, and section 6 gives the proof command's
  first step the plant the review names.
- M4: the plans record is not edited. A deviation record of unit 2 corrects its two "Proof runs at" cells.
- L2: the score file is not made again. The comparison says that the score was run without the arms' tokens, and where
  they stand.
- M5: a second grade of three commits of arm W is being run by the main loop, and its result goes into the ledger.
  Section 8 says what was graded twice: arm T's one commit, and those three if the ledger holds them.

The checker gains the joins these need: every path of `pick#subjects` appears in section 4, and a row whose file the
judge's gate pattern matches carries the mark.

## Acceptance

The spec's AC4 to AC6, AC8 and AC9 hold on the repaired record, with the new raw file among the inputs. The script run
again prints the committed bytes. Each of the thirteen items is answered by a sentence, a figure or a deviation record
that the return names.
