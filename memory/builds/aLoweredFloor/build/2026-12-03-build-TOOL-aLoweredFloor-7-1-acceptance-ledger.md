# TOOL-aLoweredFloor-7 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-7
**Caused-by:** TOOL-aLoweredFloor-7

No merge bar, no self-test suite, no pass leg and no runner ran in this pass, and the proving verb
was run over the stub leg of the spec's section 6 only, never over a real leg. The criteria were
observed on node a by probe scripts under the session scratchpad, over a fixture repository made
with `git init` under the user temp directory and removed at the end. Where a criterion needs the
runner, a suite or the real legs (AC8, AC9, AC10), its line says what a direct check of the changed
code observed and that the run itself is owed to the close. The two new arms are written and parse.
Running them, and their staged reds, is owed to the owner's opted-in run.

**Evidences:** TOOL-aLoweredFloor-7
- AC1 — `reads ·` — the suite did not run. Each plant's edit was made to the factory's own fixture
  by a probe and `run_conform` called on it. A `paths` list beside no class conformed green. A
  `paths` that is no list, an element `{kit}/*.py`, a `paths` on a row carrying a `guard`, and a
  `paths` beside `history` each printed one `reads ·` line naming `'beta selftest'` and exited 1.
  The plant of a class outside the four still printed its line.
- AC2 — `scan_trace_gaps` — the suite did not run. The planted rows were handed to the function by
  a probe. A traced run inside its set returned no gap. A read of `other/b`, a listing of the root,
  a spawn of `bash`, `git ls-files` with no pathspec, `git ls-files -- *.py`, `git rev-parse HEAD`,
  a Python spawn with no block of its own, a declared `unused/`, and a declared path no tracked
  file matches each returned the one gap kind its plant names.
- AC3 — `prove-paths: PROVEN pp` — the verb over the fixture printed that line with 4 reads and 2
  paths and exited 0. The record then held one row for `pp` whose code files read
  `fx/helper.py,fx/reader.py`, and the check printed `paths: pp · proven`.
- AC4 — `prove-paths: UNPROVEN pp` — each of the six changes, made alone and committed over a
  record holding the row, printed that line, exited 1 and left no row for `pp`. The gap lines
  read `read · other/b`, `list · .`, `spawn · git ls-files`, `spawn · bash -c true` and
  `dead path · unused/ · no read or listing falls under it`. With `gp/f` holding `broken` the line
  ended `the leg exited 1`. A seventh run, whose reader spawned `git rev-parse --show-toplevel`,
  `git ls-files -z -- gp/` and a Python child reading `gp/f`, printed PROVEN.
- AC5 — `paths: pp · unproven · proof stale` — a byte added to the reader, a byte added to the
  helper, and a word added to the argv of `pp` each printed that line. With the `purpose` of `pp`
  reworded the check printed proven, and with the record deleted `unproven · no proof row`.
- AC6 — `grep -c 'read_path_proofs' tools/run-gates/run-gates.sh` — it printed 3, and the grep for
  `is keyed on the whole tree` printed 1. The two `keypaths` hits sit in the row-reading loop,
  above the guard pass and above `input_key`.
- AC7 — `derive_impure_reason` — the spec's one-line probe printed `''` and then `'clock: c'`.
- AC8 — `GATE reuse pp` — OWED to the close: the arm is a suite arm and the runner did not run in
  this pass. Observed instead, by probes that start no runner. The manifest program and the
  row-reading loop, cut from the runner's source and sourced over the fixture, gave `pp` the key
  specs `fx/ gp/ fx/reader.py` and printed the fallback line for a row with no proof row, a
  guarded row, a proven list that is not plain, a stale proof and an absent proof reader. The key
  composition, cut the same way, kept the key of `pp` across a commit under `other/` while the
  keys of two whole-tree legs moved, and moved it on a line committed to `gp/f`.
- AC9 — `prove-paths: PROVEN` — OWED to the close: the runs start gate checkers and are the main
  loop's. The record ships with its header and no row, and no manifest row declares `paths`.
- AC10 — `python tools/run-gates/profile_bar.py` — OWED to the close: the bar is the main loop's. Answered on
  2026-12-04 in the last section, by `grep -c '"paths"' tools/gate-legs.json`, `--paths-check` and the bar's
  `run-gates: paths` lines.
- AC11 — `grep -c 'prove-paths' tools/run-gates/README.md` — it printed 3, and the grep for
  `a class outside the four` printed the line naming `paths` as the member that is no class. The
  runner's version line moved from 1.66 to 1.67 with the README's marker.
- gate — `lexicon naming predicates` — `python tools/lexicon/lexicon.py` exited 0 on `lexicon OK`,
  and none of its offender rows names a function this unit minted.
- arms — the arm in `tools/run-gates/run-gates.evidence.test.sh`, P1 to P5 with its fixture line,
  is unrun, and its floor was raised by nine, a count read off the arm. The arm in
  `tools/govkit/selftest.py`, `check_paths_emission`, is unrun as a suite arm. Its body was run as
  a scratch script over a scratch gov and target, where the applied row declaring `paths` alone
  carried no `impure` and the row declaring `clock` beside it carried `clock: c`. That suite
  carries no assertion floor to raise. Their RED-first observations are owed to the close.
- note — an import's read of its `__pycache__` file is traced as a read, whether or not the file
  exists, so a module declared as a single file leaves a `read` gap. A set declares the module's
  directory.

## 2026-12-04 — the owed suite arms, run by the main loop

The owner typed `slow suites: all` on 2026-12-04. The main loop ran these on node a.

- `run-gates evidence` at `4bcf07ff9`: arms P1 to P5 printed 9 `ok` lines and no FAIL. The suite's
  one FAIL, AC2, also prints at main `6dbd38193`.
- `python tools/run-gates/leg_factory.py --selftest`: `PASS — the leg-factory fixtures, 49 cases`.
  `python tools/run-gates/py_reads.py --selftest`: `33 of 33 plants held`. Both at `eebc2fc92`.
- `govkit selftest` at `eebc2fc92` exited 1 in 336 s (DERIVED, the run's `wall=` line). It printed four FAIL lines (aRF-1 AC9, aRF-42
  rev-3 AC9, aHI-5 AC4, reviewer-merge-rm-ac1), then stopped on a traceback inside
  `check_reviewer_merge`, at the roles kit's install lookup. At main `6dbd38193` it prints the same
  four FAILs and the same traceback, in 348 s (DERIVED, the run's `wall=` line); aHI-5 AC4 names line 11196 there and 11206 here, the
  ten lines this unit added above it. The traceback falls before AC7's arm, so the suite never
  reaches it on either tree.
- AC7's arm, `check_paths_emission`, was therefore run alone by importing the suite and calling it
  over a temp directory, at `e503ae1ae`. It printed three `ok aLF7-AC7` lines and no FAIL.
- AC10 — `grep -c '"paths"' tools/gate-legs.json` printed 0 at `e503ae1ae`, and
  `python tools/run-gates/py_reads.py --paths-check` exited 0 with no `paths:` line. The push-shaped
  bar of the refused landing at `4bcf07ff9` printed no `run-gates: paths` line, since no manifest
  row declares `paths`. So 0 legs reused on a path set, summing 0 s (DERIVED, no row declares `paths`), beside ledger 7-2's upper bound
  of 475.5 leg-seconds.
