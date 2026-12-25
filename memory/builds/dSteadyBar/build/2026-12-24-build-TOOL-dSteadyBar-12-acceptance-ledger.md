# TOOL-dSteadyBar-12 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-12
**Caused-by:** TOOL-dSteadyBar-12

This pass ran no merge bar, no suite and no slice of one. The one gate it ran is the naming lexicon, which exits 0 over
the tree. It read red over the pass's first commit, for a function named `timeout` in the canary, and the second commit
took that function out. The pass started from base `b74b73c771`. Each run below is a probe on node d. A
staged break is a scratch copy of the file, never an edit of the tree. "The reviewed tip" is `1f557695`.

The pass's own rule forbids a slice of a suite, so AC3 to AC6 were not read through the suite excerpts they name. The
code and the stubs those arms rest on were probed directly, and each arm's own run is owed to the close, below.

**Evidences:** TOOL-dSteadyBar-12
- AC1 — `ended mid-scan` — the tick probe read `foreign` 0 there, in `started mid-scan` and in `admitted mid-scan`, and
  1 in `in neither`. Over the reviewed tip `ended mid-scan` read 1. With the second read taken
  out, the arm's cases for the other two printed `FAIL`.
- AC2 — `ps gone` — the stop probe printed it with a caller rc of 143, 137 and 143 for `TERM`, `KILL` and `group`. Over
  the reviewed tip it printed `ps alive` for all three. With the `trap` line out, only `group` printed `ps alive`.
- AC3 — `failrows` — `measure_foreign`, sliced out and driven over the suite's stub text, printed `unknown`. With the
  test weakened to `[ -z "$rc" ]` it printed 0, a number. The arm's own run is owed.
- AC4 — `measure_foreign` — over the changed function `check_ps_gone` answered that the breached `ps` was logged and
  gone. With its `kill -9` line out, and with `$pid` off that line, it named a live pid. Over an absent log it answered
  `none was logged`. The arm's own run is owed.
- AC5 — `kid.py` — the stub `govkit.py`, its lines checked to be the suite's, left no `.pyc` under the variable, `far`
  under `-B` alone, and `far` and `sib` under neither. The assertion in 13b reads a whole fixture bar, so its run is owed.
- AC6 — `run_leg_reap` — sliced out and driven at a live process, it ran the reap stub and left no `.pyc` on either
  `CEILINGS_LIVE` branch. With `-B` off one branch, that branch alone left `reap_sib`. The scope stub left `scope_sib`
  only without `-B`. The section's own run is owed.
- AC7 — `test_tick_members` — every check printed `ok` through a driver that calls the arm alone. With the print, the
  latch or the per-leg catch taken out, a check printed `FAIL`.
- AC8 — `arms none` — the grep over the build README printed 0, and 1 over the reviewed tip's.
- AC9 — `known, unread` — it read `foreign` 0 and `recycled, unread` read 1. The reviewed tip read 1 for both. In the arm,
  the known ids taken out red the first and the start test taken out red the second.
- AC10 — `just before and just after` — each of the three files counts 1, `however its caller is stopped` counts 1 in
  each of its two, and the floors read 418 and 635.
- AC11 — `census.tsv` — a `--serial --census-every 2` run over two short legs in a scratch repository exited 0, and both
  `foreign` cells held a number.
- seen-red — `measure-legs selftest` — red `facf0c1c33` — green `facf0c1c33` — the first job read, the second, the known ids, the start test, the print, the latch and the catch taken out one at a time, each red by its own case; `test_tick_members` called alone
- seen-red — `run-gates evidence` — red `facf0c1c33` — green `facf0c1c33` — the kill put back in the caller, by the runner at `1f557695`: the three caller-stopped arms; excerpt run alone, the suite itself not run
- seen-red — `run-gates evidence` — red `facf0c1c33` — green `facf0c1c33` — the `trap` line taken out: the group arm, red in two of three runs, since the inner shell may kill the `ps` before the group's TERM reaches it
- seen-red — `run-gates evidence` — red `facf0c1c33` — green `facf0c1c33` — the exit test weakened to `[ -z "$rc" ]`: the `failrows` case
- seen-red — `run-gates evidence` — red `facf0c1c33` — green `facf0c1c33` — the kill line taken out: both sleep cases and the three caller-stopped arms
- seen-red — `run-gates canary` — red `facf0c1c33` — green `facf0c1c33` — the `env=` taken off the `govkit.py shipped` child, then `-B` in its place: 13b's bytecode assertion; excerpt run alone, the suite itself not run
- seen-red — `run-gates canary` — red `facf0c1c33` — green `facf0c1c33` — `-B` taken off each of the three process-monitor spawns in turn: that spawn's own assertion of section 17

Owed to the close: the direct RED check of each `New arm:` line of §7 in the two shell suites, on the breaks it names,
and the whole runs of `run-gates evidence`, `run-gates canary` and `measure-legs selftest`, which wait for the owner's
typed opt-in. The profiler's arm was seen red here on all seven of its breaks.
