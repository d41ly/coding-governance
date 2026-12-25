# Four concept tests: the wait, the slow dispatch, side-by-side units, missing files

**Serves:** research TOOL-aCountedHours-36 TOOL-aCountedHours-37 TOOL-aCountedHours-38 TOOL-aCountedHours-39
**Caused-by:** TOOL-aCountedHours-36

kind: research-return

W is dWellOiledMachine and L is dLinkedLibrary. Each test replayed their real history on scratch copies, so no product
code changed. Every figure is PINNED 2026-12-22 on node a, which other projects kept busy, so a wall-clock figure compares two runs
and predicts nothing. The scripts are in `2026-12-22-build-TOOL-aCountedHours-2-concept-tests-instruments.md` beside this record.

Two skeptics then tried to refute the 16 claims of the first draft. They confirmed 12 and refuted parts of 4: C9, C10, C12 and
C16. This text holds the corrected claims, and each correction is marked.

## The answer

| Test | Candidate that won | What it buys | What it still needs |
|---|---|---|---|
| 1 No wait for quick checks | check a separate copy of the finished unit | 4 to 6 h on W and 2 to 4 h on L at 3 minutes a check; 15 to 30 h and 9 to 18 h at 12 to 15 minutes | a red found in the copy carried to the run's ledger (PINNED 2026-12-22) |
| 2 Faster dispatch and audit | read the unit's status before its history | late in W the audit falls from 190 to 7 s and a dispatch from about 300 to 45 s | the notice of finished units cut short (PINNED 2026-12-22) |
| 3 Units side by side | start two units that share no file and no declared dependency | up to 1.31x on W and 1.42x on L with two lanes | the run told to start two; the tool that merges them back exists |
| 4 Missing files | the builder adds the file itself | 86 of 89 short units covered, against 67 for the filed idea | the step text, and the gate-list refusal |

## Test 1: no wait for the quick checks

Three real pairs of consecutive units of this build were run. The finished unit was checked in its own copy while the
next unit was written and committed in the run's tree.

- C1. The verdict of all 28 legs equalled that of a quiet run, in all three pairs. The checks took 173, 131 and 134 s against (PINNED 2026-12-22)
  177, 113 and 116 s quiet. Making the copy took 11, 56 and 14 s. In the first pair the next unit's own check stopped on a (PINNED 2026-12-22)
  stale index and gave no verdict, so only two pairs ran both checks to the end.
- C2. Control: when the next unit was written in the tree being checked, a green unit read red. The hygiene leg failed on the
  half-written records.
- C3. A failure planted in the finished unit redded three legs in the copy. `readOpenReds` in
  `tools/hooks/scratch-guard.js` saw none of them from the run's tree, because it reads that tree's ledger alone. With the
  red rows copied across it returned all three, also after a later commit.
- C4. The hours are modelled with one builder. A unit that depends on an earlier one, or shares a file with it, still waits
  for that one's checks. The next unit in line was free to start in 74 of 170 cases on W and in 43 of 82 on L.

The other candidate, building the next unit in its own copy, is test 3's.

## Test 2: faster dispatch and audit

`read_open_passes` walks the history once per dispatched unit and only then asks whether the unit is finished. The change moves
one line, so finished and deferred units are skipped before the walk.

- C5. The audit's standard output was identical at 26 points in the two builds' histories, once the ages in it are removed.
  A unit was open at 15 of them; the others compare two empty answers. Reading the code gives the same result: the order of the
  three tests cannot change which rows are printed.
- C6. The audit took 7 s against 190 s at W's 334th dispatch row and 6 s against 83 s at L's 141st. Today's cost grows with the (PINNED 2026-12-22)
  rows, and the changed one stayed between 6 and 10 s. (PINNED 2026-12-22)
- C7. The notice on standard error grows from 1 line to 170 late in W, because it now names every finished unit.
- C8. A dispatch on W's finished tree took 49 and 40 s against 292 and 303 s, each up to the same refusal by the spec-token (PINNED 2026-12-22)
  checker. That checker alone took 38 and 29 s, so it is most of what a changed dispatch costs. (PINNED 2026-12-22)
- One shared history read and a remembered answer were the filed candidates. Neither is needed, and a remembered answer
  can go stale when a merge brings an older commit in.

## Test 3: units side by side

A pair is truly dependent when the later unit's code uses a name the earlier one introduced.

- C9. Holding on declared dependencies and shared declared files gives 1.31x on W and 1.42x on L with two lanes, and 1.35x and
  1.43x with three. CORRECTED: the draft set this against 1.14x and 1.19x for today's order refusal, which modelled a stricter
  rule than the code. The refusal looks only at earlier units not yet dispatched, so with it kept the figures are 1.23x on W
  and between 1.31x and 1.41x on L. Removing it adds little.
- C10. Of the pairs run together with two lanes, 1 of 93 on W and 0 of 54 on L were truly dependent. The one is unit 992 before
  unit 85. A wider definition of a new name found no further case. CORRECTED: in three more pairs one unit wrote a file that only
  the other had declared; the draft said neither had. The commit check on declared files stops that today.
- C11. Also holding a pair when one spec names the other's id removes the wrong pair and cuts the gain to 1.17x and 1.09x.
- C17, added after the skeptics and checked by nobody else. Units run one at a time because `tools/workflows/unattended-build.js` says dispatch is strictly
  sequential, and because every unit is specced with an order of its own, so no group is ever marked parallel. The way to run two
  exists: one harness call per unit in its own copy, then `tools/unattended/pass-tree.sh --merge`.
- C18, added likewise. 341 pairs of free neighbours were merged as if each had been built in its own copy. Leaving out what that tool or the
  main loop already settles, the generated files, the generated regions of the build README and the run-state file, a hand-written file conflicted in at
  most 3 of 225 pairs on W and 0 of 116 on L. Four units also edited the README by hand, which this count does not separate.
- C19, added on 2026-12-23 while unit 39 was specced, and checked by nobody else. C9 left the build folder, the kickoff stamp and the lexicon file
  out of the compared paths, and the draft spec did not. With only generated files left out, two lanes give 1.16x on W and 1.38x on L.
  Leaving out the build's own folder too gives 1.25x and 1.41x, the order refusal kept in both. 79 of 172 W units declared the build's README. Of
  neighbouring units, 3 of 171 on W and 1 of 82 on L shared only a register or the kickoff stamp. (PINNED 2026-12-23)
- A change of behaviour behind an unchanged name is only bounded: at most 1 pair on W and 5 on L.

## Test 4: missing files

Of 255 units, 166 were declared wide enough and 89 needed a path outside their first declaration. (PINNED 2026-12-22)

- C12. Deriving the companion files at dispatch covers 8 of the 89. It also raises the colliding pairs from
  5,580 to 6,115 of 18,109. CORRECTED: the filed idea has a second half, a builder with no open sibling widening its own set.
  That half covers 65, and both together cover 67.
- C13. Letting the builder add a path, refused only where another open unit holds it, covers 86. The other 3 are refused by the
  rule, one of them over a file its holder never wrote. Only 24 of the 89 had another unit open, so test 3 will raise the refusals.
- C14. The missing paths were mostly written by hand: about 254, against 23 kickoff stamps, 19 rendered files and 7 templates.
- C15. Generated files have been admitted undeclared at commit since `d511de2710`, and the builder's role and step text do not say so. `tools/gate-legs.json`
  is meant to be among them and is not: its row resolves to `tools/run-gates/../gate-legs.json`, which nothing matches.
- C16. The command that adds a path failed in W because it timed out, because the order refusal stopped it, or because the
  spec-token checker refused a spec. CORRECTED: that last refusal covers legs that already existed and another build's spec, not only
  a unit's own new leg. Test 2 removes the timeouts, and the other two need their own change.

## Found on the way

- Two prompt writers that framed at the same moment got one file number, and the second prompt overwrote the first. The spawn
  guard would have refused the lost one by its hash. Filed as TOOL-aCountedHours-34.
- The unmatched `tools/gate-legs.json` row of C15 is filed as TOOL-aCountedHours-35.

## What this does not show

- No live build ran under any of the four. The gains of tests 1 and 3 are modelled schedules and overlap, so they do not add up.
- Test 3 assumes a dispatch costs a tenth of what it did, which test 2 has to deliver first.
