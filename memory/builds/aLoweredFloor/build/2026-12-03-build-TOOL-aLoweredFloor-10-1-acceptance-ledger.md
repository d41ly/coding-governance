# TOOL-aLoweredFloor-10 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-10
**Caused-by:** TOOL-aLoweredFloor-10

No merge bar, no self-test suite, no pass leg and no `py_reads.py --selftest` ran in this pass. The
criteria were observed on node a by probe scripts under the session scratchpad, over fixture
repositories made with `git init` under the user temp directory: one rebuilt the evidence suite's `pp`
lineage scratch by hand and replayed P1, P5, P2 to P4 and N1 to N5 with copied runners, one rebuilt
canary arm 15's stub pair, and one lifted the selftest's new nested function out by `ast` and called
it. The fixture bars were copies of the runner run in those repositories, the spec's fixture bars. The
new arms are written and `bash -n` clean. Running them, and their staged reds inside the suites, is
owed to the owner's slow-suite opt-in, which the owner left owed on 2026-12-03.

**Evidences:** TOOL-aLoweredFloor-10
- AC1 — `GATE skip  pp` — with the built runner, the scoped bar at P5's new place, after P1, printed
  `GATE skip  pa`, `GATE ok    pp` and no `paths — pp is keyed on the whole tree` line. With a scratch
  copy whose guard pass reads `keyspecs[$i]` in place of `guards[$i]`, the same bar printed
  `GATE skip  pp`: RED observed. With that copy and the run taken after P4's byte in the reader, P5's
  old place, it printed `GATE ok    pp` and no skip, the vacuity S1 removes. The grep for `^# P[25]`
  prints the P5 line before the P2 line, and P5's block holds the fallback control.
- AC2 — `keeps its guard's key` — the fixture's row `pg`, guard `gg/` and `reads.paths`, printed
  `run-gates: paths — pg keeps its guard's key: its reads.paths is not used` and no whole-tree line for
  `pg`. A scratch copy without the `!guarded` case arm printed
  `run-gates: paths — pg is keyed on the whole tree: guarded`: RED observed.
- AC3 — `scoped` — `grep -cF` for the three writers' `printf 'scoped\t` prints 3 [PINNED, one per
  writer: the wall-breach RED, the REFUSED and the final]. Over arm 15's stub pair rebuilt by hand, a
  `GATE_FULL` bar closed `gates GREEN — 1/1 legs passed (1 scoped)` with the record's `scoped` 1, a bar
  at `GATE_BASE=HEAD` with the parent guard-skipped carried `scoped` 0, and a bar whose one leg is
  `subject` `kit` exited 2 with `verdict` REFUSED and `scoped` 0.
- AC4 — `no reason literal` — `grep -c keypaths` prints 0. The lifted `scan_reason_literals` read the
  built runner and returned no miss over 5 literals [DERIVED, the four the spec pinned at `107fa894`
  plus the read loop's new `'!guarded'` case pattern]; with `guarded` dropped from `PATHS_REASONS` it
  returned `guarded` twice; over the runner with every literal stripped it returned
  `no reason literal`; over the planted text it returned `planted`. The selftest run itself is OWED
  to the close.
- AC5 — `not plain` — the probe staged N1 to N4 in order with the built runner and each passed: `pn`
  named `not plain` and executed with `pa` reused; with `py_reads.py` deleted the bar exited 0, named
  `no proof reader` and executed `pp`; with `pp`'s row deleted it named `no proof row`; `pg` was reused
  after the `gp/f` commit and executed after the `gg/` commit under `GATE_REUSE=1`. RED observed on
  each staged break of section 7: N1 without the `not plain` assignment lost its stderr line, N2 with
  the proof import re-raising exited 2, N3 with a `read_path_proofs` answering proven for a missing row
  printed no `no proof row`, and N4 as in AC2.
- AC6 — `GATE ok    pd` — the built runner printed `GATE ok    pd` and `GATE reuse pa` under
  `GATE_REUSE=1`. A copy without `build_input_keys`' dash branch printed `GATE reuse pd`: RED observed.
- AC7 — `KIT_RUN_GATES_VERSION=1.71` — the runner reads 1.71 [DERIVED, one minor step past the 1.70
  the tree held at `ff808621`] and the README marker on line 3 the same. The README holds the guarded
  wording once and names `PATHS_REASONS` and `SCOPE_REASONS` beside their reason lists, and
  `help/pass-legs.md` names `scoped` in the run record. The evidence floor reads 399 [DERIVED, 389 at
  `ff808621` plus 10 new `ok … || nope` pairs: P5's control, N1's three, N2's one, N3's one, N4's
  three, N5's one] and the canary floor 526 [DERIVED, 524 plus arm 15's two reads], each under a
  comment naming TOOL-aLoweredFloor-10.

## What the close owes

Each `New arm:` line of the spec's section 7, observed RED on its staged break inside its suite and
GREEN restored: P5 and its control, N1 to N5, arm 15's two record reads, and the selftest's reason
check. The evidence and canary suites are slow and run only on the owner's typed opt-in; the
selftest is a direct `--selftest` run. Then the bar, once.
