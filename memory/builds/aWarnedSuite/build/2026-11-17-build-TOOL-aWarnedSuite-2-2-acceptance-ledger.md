# TOOL-aWarnedSuite-2 — acceptance ledger, the fix pass for the closing review's blocker

**Serves:** journal TOOL-aWarnedSuite-2
**Caused-by:** TOOL-aWarnedSuite-2

This pass fixes finding 10 of `2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1.md` and
adds the parse and column arms to the checker, recorded as `2026-11-17-build-TOOL-aWarnedSuite-2-deviation-21.md`.
No merge bar, no self-test suite and no slow suite ran in this pass. The scratch-guard hook refused
the checker itself, as the leg `slow suites carry the opt-in block`. So the two new functions,
`check_carrier_parse` and `check_marker_columns`, were loaded from the checker by `importlib` and
called directly. Their inputs were a scratch copy of the broken blob, the fixed file, and the tree's
carriers as `git grep -l` lists them. The broken blob is `tools/hooks/scratch-guard.test.sh` at the
pass's base `8ea755fd0`. The checker's own runs are owed to the close: its exit 0 on the fixed tree,
and its exit 1 on the staged break with a `git checkout --` restore.

**Evidences:** TOOL-aWarnedSuite-2
- AC1 — `python "$CHECKER"` — OWED to the close: the hook refused this pass that run. Observed
  instead: over the tree's carriers, 47 shell and 14 Python (DERIVED, `git grep -l` over the
  pass's tree), the parse arm and the column arm each returned no finding. `bash -n
  tools/hooks/scratch-guard.test.sh` exited 0. The `sed -n` range at
  `tools/hooks/scratch-guard.test.sh@ee848fd7:1749`, run over the file, extracted one block of 47 lines (DERIVED, `wc -l`
  over the extract), with one opening marker. That extract equals `tools/hooks/scratch-guard.test.sh@ee848fd7:19`
  to `:65` byte for byte under `cmp`, and so does the same range over `tools/lib/suite-grant.sh`.
- AC2 — `git checkout --` — OWED to the close for the checker's exit 1 and a restore by that
  command once this commit lands. Observed instead: with the broken blob staged at
  `tools/hooks/scratch-guard.test.sh`, the parse arm printed
  `slow-suites: tools/hooks/scratch-guard.test.sh does not parse under bash -n: tools/hooks/scratch-guard.test.sh: line 1749: syntax error near unexpected token`,
  followed by the quoted paren. The column arm printed
  `slow-suites: tools/hooks/scratch-guard.test.sh@ee848fd7:1749 holds the check_suite_grant opening marker at column 12, off its own marker line`.
  After the fixed file was copied back, both arms named nothing. A scratch fixture holding the two
  blobs side by side gave the same two findings for the broken copy and none for the fixed copy.
  The parse arm runs one `bash -n` process per carrier. It took 1.92 s and then 6.46 s over the
  tree's carriers (PINNED, two probe runs on node a, 2026-11-17). One bash looping `bash -n` over
  the same carriers took 7.34 s, against 3.23 s for one process each (PINNED, one probe on node a,
  2026-11-17), because the loop forks one process per carrier anyway. One process per carrier stays.
