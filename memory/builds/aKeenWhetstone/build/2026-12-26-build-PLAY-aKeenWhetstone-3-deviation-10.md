# PLAY-aKeenWhetstone-3 deviation 10 — a sensitivity script with its output joins the raw files, the ranking gets a table of its own, and the checker gets joins for both

**Serves:** deviation PLAY-aKeenWhetstone-3

- **Departs from:** PLAY-aKeenWhetstone-3@rev-1 [§3 §4]
- **Hand-off:** spec-to-code
- **Before:** the unit's folder holds twelve named files, a figure has one of seven tags, section 3 holds the verdict lines and what they mean, the checker's `commit` kind covers the graded commits alone, and unit 2's instruments are the only source of figures.
- **After:** two more files stand beside them, `14-sensitivity.py` and `15-sensitivity.json`, and the tag `sensitivity` names the second. Section 3 has a table of both scores under seven readings, the last two of which change two inputs together. The Why cell of each proven commit names the parts of the proof that were read and those owed. The `commit` kind also reds a row whose file the judge's gate pattern matches with no `gate edit` in its Change cell, the mark on any other row, a file of `pick#subjects` that section 4 does not name, and a proven commit whose Why cell does not end in the parts of the proof it owes. The `measure` and `source` kinds also hold the ranking table to its columns, its rows and the place each cell cites. The `figure` kind also reds a `proof` part of the sensitivity file that the verdict files do not give, and the `uncited` kind a count of proven, timed or owing commits written in words. The two fix passes' commits also hold deviation 9 of unit 2, this record and the index render of the pre-commit hook.
- **Cause:** review finding
- **Reason:** items H1, H2, M2, M4, M6 and M7 of the closing review's round 1, and M1, M2 and M4 of its round 2, need figures that no raw file holds, and a figure typed into the comparison would have no source. The ten raw files, the score, the verdicts, the losing conditions and the recommendation rule are unchanged.
- **Evidence:** the two fix briefs of this unit, and the script, which refuses where its own base reading is not the one in the committed `12-score.txt` or its flights and looks are not the replay's. Each join was seen red once in a scratch copy, exit 1. `commit`: the mark removed, the mark put on the row of `3058e5a36b`, the mark written as `not a gate edit:`, `tools/memory-tree/tree_lib.py` not named, a part dropped from the owed list of `85e4fe8e24`. `source`: two cells of the ranking swapped with their sources. `measure`: a row of the ranking deleted, two of its columns renamed, the table taken out. `figure`: a count in `proof` changed, a `speed` in a verdict file changed, a wrong count cited. `uncited`: two counts put back into words. (DERIVED from the builder's probe, node a, 2026-12-26)
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-3
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
