# TOOL-aWarnedSuite-2 — acceptance ledger

**Serves:** journal TOOL-aWarnedSuite-2
**Caused-by:** TOOL-aWarnedSuite-2

No merge bar, no self-test suite, no real slow suite and none of the three bar or self-test runners
ran in this pass. The criteria were observed by probe scripts under the session scratchpad, over
fixture repositories made with `git init` or `git clone --local` under the user temp directory and
removed at the end, and by the checker run over the working tree. Where a criterion needs a runner
over a fixture population (AC9, AC10, AC11), its line says what a direct check of the changed code
observed and that the run itself is owed to the close. The new arms are written and `bash -n`
clean; running them, and their staged reds, is owed to the owner's opted-in run.

**Evidences:** TOOL-aWarnedSuite-2
- AC1 — `— OK` — `python tools/check-slow-suites.py` exited 0 with one summary line ending
  `— OK` that counted 70 slow rows over 56 scripts, 43 shell and 13 Python, and 3 runners, at <!-- PINNED -->
  the bound read from `tools/check-spec-tokens.py`. A scratch probe reading `tools/gate-legs.json`
  and `tools/run-gates/selftest-budgets.txt` itself derived the same 70 rows, 56 scripts, 43 shell <!-- PINNED -->
  and 13 Python. Before any carrier was wired the checker exited 1 over the same counts with 59 <!-- PINNED -->
  findings.
- AC2 — `tools/run-gates/run-held-wsl.sh` — the breaks probe staged three breaks one at a time and
  restored each from a scratch backup, because the work was not yet committed for a `git checkout --`.
  The call line deleted from the driver suite printed `no call to check_suite_grant`; the twin
  deleted from the govkit suite printed `carries no opt-in block`; the block deleted from that
  runner printed `the runner tools/run-gates/run-held-wsl.sh carries no opt-in block`. Each
  exited 1 and each restore exited 0.
- AC3 — `outside the slow set` — the block and its call lines copied into
  `tools/hooks/format-guard.test.sh` made the checker exit 1 with that line naming the file; the
  restore exited 0.
- AC4 — `slow-suites: REFUSING` — `TWIN` moved aside made the checker exit 2 with
  `slow-suites: REFUSING — the canonical tools/lib/suite_grant.py is missing`; moved back, exit 0.
- AC5 — `sh copies 46 drifted 0` — the parity probe, extracting with the parity table's own `blk`,
  printed that line and `py copies 13 drifted 0`.
- AC6 — `skipped — fxsuite.py · owner opt-in absent` — with `CLAUDECODE=1` and a valid
  `CLAUDE_CODE_SESSION_ID` and no grant, the wrapper launch, the `bash -c` launch and the direct
  `python` launch each printed that line first, left no sentinel and exited 77. After
  `node tools/hooks/scratch-guard.js` took a `UserPromptSubmit` payload whose prompt held
  `slow suites: fxsuite.py`, all three printed `BODY-RAN`, left the sentinel and exited 0.
- AC7 — `twin 6 agree 6` — over the six hand-written grant files, each written immediately before
  its launch, the shell and Python fixtures exited 77, 77, 77, 0, 0, 77 alike, for the line naming
  another suite, another session, `$EPOCHSECONDS - 43201`, `$EPOCHSECONDS - 43199`, `all`, and no
  file. The two refusals, suite name masked, were the same bytes. With the twin's lifetime set to
  43199 in a scratch copy, part 2n of the parity suite, run alone as extracted, failed on the 43199 <!-- PINNED -->
  case naming shell 0 and python 77.
- AC8 — `BODY-RAN` — the nest probe granted an outer fixture suite alone; it ran an inner fixture
  suite in a second `git init` repository with no grant, which printed `BODY-RAN` and exited 0. With
  `unset CLAUDECODE` deleted from the outer copy, the inner suite printed its refusal and exited 77.
- AC9 — `1 skipped` — OWED to the close: the runner over a fixture population is a self-test runner
  run, which this pass does not make. Observed instead: the three awk programs of the population
  check, run over a hand-made three-row population, named the two scripts, joined the carrier's two
  row names, and dropped exactly the carrier's rows. The arm `WS2 AC9` in
  `tools/run-gates/run-selftests.test.sh` asserts this criterion and is `bash -n` clean.
- AC10 — `GATE skip` — OWED to the close for the runner run itself. Observed instead: `report_one`
  and `derive_leg_script`, extracted from `tools/run-gates/run-gates.sh` and run over a hand-made
  work directory, printed `GATE skip  carrier  (skipped — owner opt-in absent: fx/fxslow.sh)` with
  the phrase line under it for the `optin` leg, the same skip line for the leg that exited 77, and
  `GATE ok    plain`, with `skips=2 optins=2 c_ran=1 fails=0`. Arm 9w of the canary asserts the
  criterion and is `bash -n` clean.
- AC11 — `run_one` — OWED to the close for the runner run itself. Observed instead: `run_one`,
  extracted from `tools/unattended/run-unattended-gates.sh`, printed a `skipped` line for
  `kit gate` ending `(owner opt-in absent)`, with the block's two lines indented, for a command
  exiting 77, and set
  `sk=1` with `st=0`; a passing command printed `ok` and left `st=0`.
- AC12 — `owner opt-in absent` — in a `git clone --local` fixture carrying the pass's files and one
  uncommitted file, the WSL runner under `CLAUDECODE=1` with no grant printed the refusal lines and
  `run-held-wsl: 51 held leg(s) lack the owner's opt-in, so neither half runs`, with no dirty-tree <!-- PINNED -->
  line, and exited 77. With a grant of `all` it reached the dirty-tree refusal and exited 2. With
  `--leg true` it exited 0.
- AC13 — `owner opt-in absent` — under `CLAUDECODE=1` with no grant, an unknown mode of each flag
  module and `check_policy.py --fixture` with an unknown case name each reached its own usage or
  case refusal and printed no `owner opt-in absent`. The exact commands the criterion names are a
  pass leg and a policy case, which the close runs; the hook refused this pass the suite mode of
  `routed_commits.py`, which is the refusal the criterion's other half depends on.
- AC14 — `python tools/run-gates/owed_rows.py --base a13fb796` — it printed no `owed —` line, one
  `deferred —` line for the leg's ceiling evidence, and exited 0. `python -c` over
  `tools/gate-legs.json` found one row named `slow suites carry the opt-in block`, chunk
  `declarations`, subject `repo`, ceiling 300.
- AC15 — `FLOOR_ASSERTIONS` — `bash -n` exited 0 on each of the three suites. `grep` found the
  `check_suite_grant|` and `suite_grant_py|` parity rows, the part 2n label `WS2 the opt-in block`,
  the three `WS2 AC9` arms and the eight `WS2 AC10` assertions, and `FLOOR_ASSERTIONS=464`. <!-- PINNED -->
- AC16 — `GATE skip` — `grep` over `PAGE` found `GATE skip`, `verdict skipped`,
  `unattended gates SKIPPED`, `unset CLAUDECODE` and `suite_grant.py`.
