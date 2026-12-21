# TOOL-dLeanLanding-2 — acceptance ledger

**Serves:** log TOOL-dLeanLanding-2
**Caused-by:** TOOL-dLeanLanding-2

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's pass-time probe of this unit's own code on 2026-12-20, node d, from base `35cafed2`, whose
`tools/` equals section 6's `8350e9ec`. Fixture X was built as section 6 states it under a short path below
`%TEMP%`; the slice probe, `u2-slice.sh`, and the counting shim, `countpy.sh`, were written into the run's
scratch directory as section 6 states them. BASE's `tools/` was archived beside fixture X and, by deviation 1
of this unit, made a git repository. Two suite arms are owed a RED-first observation at the close, named by
the spec's `New arm:` lines: the `routed_commits.py --selftest` arm `dLL2 AC1`/`dLL2 AC2`, red at BASE as an
AttributeError, and `run-gates.test.sh` block 9e4, red when the scan's one call is replaced by a call per
subject. The pass observed both breaks by direct probes, not by the suites: the AC1 probe against BASE's
module raised `AttributeError: module 'routed_commits' has no attribute 'read_newest_units'`, and a probe
mirroring block 9e4's two stub kits read `starts 2` under BASE's runner and `starts 1` under this one.

**Evidences:** TOOL-dLeanLanding-2
- AC1 — `routed_commits` — `read_newest_units(X, "HEAD", P)` over the guide, `src/a b.md`, the unspecced file and `roster slot x` returned `['TOOL-tFix-1', 'TOOL-tFix-1', '', '']`, equal to the single-path list.
- AC2 — `the commit log cannot be read: planted` — with `routed_commits.read_commits` wrapped to raise `ValueError("planted")` for `src/none.txt` alone, that entry was a Refusal with that text and the other three equalled AC1's.
- AC3 — `$SCRATCH/base-run-gates.sh` — the slice under the worktree runner and under `$SCRATCH/base-run-gates.sh`, both with `KITDIR=$W/tools/run-gates`, gave an empty `diff`; `$SCRATCH/pystarts` read 1 and 4; the output held `GATE warn  sizer  (src/guide.md: d; grown by TOOL-tFix-1)` and the unspecced file's line ending `no commit touching it names a specced unit; grown by -)`.
- AC4 — `$SCRATCH/pystarts` — with `KITDIR=$R/base/tools/run-gates`, `$R/base` a git repository by deviation 1, the worktree runner's output equalled AC3's and `$SCRATCH/pystarts` read 1; BASE's runner over the same kit also equalled it, at 4 starts.
- AC5 — `no memory-tree kit to attribute it:` — with `KITDIR` an empty directory under the scratch directory both outputs were equal, all five non-empty subjects' lines held `no memory-tree kit to attribute it:`, and the counts read 1 and 4.
- AC6 — `.memory-tree.conf` — with `.memory-tree.conf` moved out of `$R/x` both outputs were equal, all five read `the attribution failed: routed-commits REFUSED — no .memory-tree.conf at`, and the counts read 1 and 4.
- AC7 — `$SCRATCH/countpy.sh` — with `$SCRATCH/countpy.sh` exiting 1 before python both outputs were equal and all five non-empty subjects read `the attribution did not run`.
- AC8 — `read_newest_units` — `grep -n "read_newest_units"` matched `tools/run-gates/README.md` and `tools/memory-tree/README.md`, and `grep -n "one python process"` matched `help/size-caps.md` and `tools/run-gates/README.md`.

## Fix pass TOOL-dLeanLanding-2, 2026-12-21

The pass leg `install-prefix (shipped surface)` read block 9e4's two stub-module paths in
`tools/run-gates/run-gates.test.sh` as spelled kit paths. The block now holds the stub kit's directory and module
names in two variables and joins them at run time, as `tools/unattended/unattended.test.sh` and
`tools/check-wiring.test.sh` build their stub kit trees; the code-line count of the file is unchanged. Observed
on 2026-12-21, node d, from base `d1bed9b3`, by builder probes, no gate and no suite:

- Block 9e4's start count: the probe mirroring block 9e4's two stub kits, with the stub paths joined from
  variables as the fixed block writes them, read `starts 2` for both kits under BASE `8350e9ec`'s runner (red)
  and `starts 1` for both under this tree's runner (green), each green run naming `grown by TOOL-tStub-1` on
  `fx/big.md` twice and `routed-commits REFUSED — planted` on `fx/bad.md` alone.
- The spelling: the joined paths expand to the same two stub paths the block wrote before, and a grep of block
  9e4 for a kit directory name followed by a file matched two lines at the base and none after. The leg's own
  command, `bash tools/check-install-prefix.sh`, was refused to this role by scratch-guard and is owed to the
  main loop.
