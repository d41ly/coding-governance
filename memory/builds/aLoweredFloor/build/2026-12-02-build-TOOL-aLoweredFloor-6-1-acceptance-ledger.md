# TOOL-aLoweredFloor-6 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-6
**Caused-by:** TOOL-aLoweredFloor-6

No merge bar, no self-test suite, no pass leg and no runner ran in this pass, and the proving verb
was run over a stub pair only, never over a real leg. The criteria were observed on node a by probe
scripts under the session scratchpad, over a fixture repository made with `git init` under the user
temp directory and removed at the end. Where a criterion needs the runner, a suite or the real
pairs (AC7, AC8, AC9), its line says what a direct check of the changed code observed and that the
run itself is owed to the close. The two new arms are written and `bash -n` clean. Running them,
and their staged reds, is owed to the owner's opted-in run.

**Evidences:** TOOL-aLoweredFloor-6
- AC1 — `python tools/run-gates/pass_legs.py --scope-check` — in the worktree it printed one line
  for each child of the spec's table, each ending `unproven · no proof row`, and exited 0. The
  proof record ships with its header and no row.
- AC2 — `scope-prove: PROVEN kid under big` — the verb over the fixture's stub pair printed one
  case line with both legs' exit statuses, then that line, and exited 0. The record then held one
  row for `kid`, and the check printed `scope: kid · proven under big`.
- AC3 — `scope: kid · unproven · proof stale` — each of the five edits, made alone to the proven
  fixture, printed that line: a word added to the argv of `kid`, a word added to the argv of
  `big`, a byte added to each script, and a second case added to the entry. With the `purpose` of
  `kid` reworded instead, the check still printed proven.
- AC4 — `scope-prove: UNPROVEN kid` — with the `kid` script printing `ROW extra` and committed,
  the verb printed that line and `missing: ROW extra`, exited 1, and the record held no row for
  `kid`. With `expect` set to `ROW nine` it exited 1 naming the case as planting nothing the child
  reports. With the `big` script exiting 0 it exited 1 naming the parent green under a red child.
- AC5 — `GOV_NODE` — with the `kid` script edited and not committed the verb printed a refusal
  naming a file that differs from `HEAD`, and with `GOV_NODE` unset a refusal naming it. Each exited
  2, and `cmp` read the proof record byte-identical afterwards.
- AC6 — `grep -c 'read_scope_proofs' tools/run-gates/run-gates.sh` — it printed a count above
  zero. The word-list grep piped to `grep -vc scoped` printed zero. The grep for the write of the
  `scoped` word printed one line, which sits after `unset _lrow _rbase _cls` and before the
  `runleg()` definition. The `skips` increment grep printed the count it prints at `4d214623`.
- AC7 — `run-gates: scope — kid runs: proof stale` — OWED to the close: the arm is a suite arm and
  the runner did not run in this pass. Observed instead, by two probes that start no runner. The
  manifest program, cut from the runner's source and run alone over the stub pair, printed twelve
  fields per row: the parent's index for the proven child, `!proof stale` after a byte was added to
  the `kid` script, and an empty field for a row with no `scope_of`. The scope pass, cut from the
  runner's source and run over a planted work directory, wrote `scoped` only when neither leg held
  an `.rc` file or a `.heldrun` marker, and printed that stderr line for an unproven leg about to
  run. `report_one`'s new arm, the closing line and the full-green stamp were read, not run.
- AC8 — `scope-prove: PROVEN` — OWED to the close: the runs start gate checkers in clones and are
  the main loop's. The case file ships the five cases of the spec's table. No case was run against
  a real leg, so whether each plant produces the row its `expect` names is not yet observed.
- AC9 — `python tools/run-gates/profile_bar.py` — OWED to the close: the bar is the main loop's.
  The record holds no row at this commit, so every child would print its ordinary verdict line.
- AC10 — `grep -c 'scope-prove' help/pass-legs.md tools/run-gates/README.md` — each file printed a
  count above zero, and the grep for the retired sentence in `help/pass-legs.md` printed zero.
- gate — `lexicon naming predicates` — `python tools/lexicon/lexicon.py` exited 0 on `lexicon OK`,
  and none of its offender rows names a function this unit minted.
- arms — the arm in `tools/run-gates/run-gates.test.sh` and the arm in
  `tools/run-gates/run-gates.evidence.test.sh` are unrun. Each suite's assertion floor was raised
  by a count read off the arm. Their RED-first observations are owed to the close.

## 2026-12-03 — the fix for the closing review's item H1

The brief is `2026-12-03-prompt-TOOL-aLoweredFloor-6-fix`. No merge bar, no self-test suite and no
runner ran in this pass. A probe script under the session scratchpad cut the scope pass and the
sample block from the runner's text, stripped of CR, and sourced each over staged `$WORK` files,
with `runleg` stubbed to leave a marker and exit 0. It ran against the runner at `199a3068e` and
against the working copy.

- At `199a3068e` the scope pass wrote `scoped` into the child's `.rc` with a `.sampled` marker, with
  an `.aged` marker and with neither. The sample block, given a `.sampled` leg whose rc reads
  `scoped`, called `runleg`, printed `nondeterministic · kid` and wrote `quarantine.kid`.
- At the fix the child with a `.sampled` or an `.aged` marker holds no `.rc`, and the child with
  neither is still `scoped`. The `.sampled` leg whose rc reads `scoped` is passed over: no `runleg`,
  no line, no quarantine file. The control, a `.sampled` leg whose rc reads `1`, still runs its
  second look, prints its line and is quarantined, so the probe can see the arm act.
- The new arm in `tools/run-gates/run-gates.evidence.test.sh`, the sampled child of a proven pair
  under `GATE_REUSE=1` and `GATE_REUSE_SAMPLE=1`, is written and `bash -n` clean, and its six
  assertions raise the suite's floor from 366 to 372. Its run, and its RED-first observation
  against the runner before the fix, are owed to the close; the evidence suite is slow and runs
  only on the owner's typed opt-in.
