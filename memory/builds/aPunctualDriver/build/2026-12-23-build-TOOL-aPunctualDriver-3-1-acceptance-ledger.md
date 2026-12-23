# TOOL-aPunctualDriver-3 — acceptance ledger

**Serves:** log TOOL-aPunctualDriver-3
**Made-by:** owner
**Caused-by:** TOOL-aPunctualDriver-3
**Origin:** written

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation is the builder's, on
2026-12-23, node a, over scratch clones of one bare remote: one held a live run, and main was pushed from the other.

**Evidences:** TOOL-aPunctualDriver-3
- AC1 — `main changed 1 path(s)` — printed by the holder's `--resume` at exit 0, then the path with main's commit and its subject,
  then the line with `git diff` and both ways out. No fetch was made by hand. The record's hash, HEAD and the porcelain
  status stood as before the resume.
- AC2 — `main changed 4 path(s)` — named a deleted spec, one edited inside a merge, one amended after a `git cherry-pick`ed copy landed and one amended
  before it. Each line carried the subject of main's own commit.
- AC3 — `main changed` — printed 0 times where main changed a file outside the folder, where it held a cherry-picked and a squashed
  copy of the run's commits, and after the run merged main.
- AC4 — `was not fetched` — printed at exit 0 with the bare remote moved away, and the list stood below it. With no remote HEAD and an empty
  `GOV_DEFAULT_BRANCH` the `is unknown` line gave its reason at exit 0.
- AC5 — `grep -n "main changed"` — found the step in both verbs guides, which are equal byte for byte, and in `help/idle-wake.md`.
  `grep -c "this driver never fetches, so"` over the driver prints 0.

**The arms, seen in scratch.** The new arms ran alone, in three parts, over a small fixture of their own. All 22 assertions passed on this driver. The breaks:

- the driver at the base: the lines of AC1, AC2 and AC4 were missing.
- the first read cut: a copy of the run's own commits was named, AC3.
- the second read cut: the list of AC1 was missing.
- the third read without `-c`: the edit made inside a merge was missing, AC2.
- the third read without `--cherry-pick`: the landed copy supplied the commit, AC2.
- each failure line cut: the assertion of AC4 on that line failed.

The function was also called alone. A branch the remote lacks, two remotes with none chosen, no remote, no merge base and
a git read that exits 128 each gave the `is unknown` line with its reason, at exit 0. A control byte in a subject was printed as a space.
Over run commit `2ebfb69673` and main `1d7a9a1e04` it named 37 paths, 27 of them specs (PINNED 2026-12-23).

What this does not check: the suite's own run, and a full resume inside a live run.
