# TOOL-dSteadyBar-3 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-3
**Caused-by:** TOOL-dSteadyBar-3

This pass ran no merge bar, no suite and no gate: it mints no function, so the naming lexicon had nothing
to grade. It started from base `c8199893f1`. Both runs below are one probe on node d: the suite's
`rec_repo`, `rec_run`, `rec_legs` and `rec_dir` helpers and the block from its `TOOL-dWitnessedBar-25`
heading to the `GATE_CAUSE` arm, cut from the suite's text and run over a scratch repository.

**Evidences:** TOOL-dSteadyBar-3
- AC1 — `cause_seen 0` — stood in the run record's `1.out` under the runner's header line, and the probe
  printed `ok — AC2 a leg's own environment holds no GATE_CAUSE`. Over the suite at the base the same probe
  failed that arm, its text printing the header line and `0` (PINNED 2026-12-23).
- AC2 — `cause_seen 1` — printed by the failing arm when the fixture's copy of the runner held `:` in place
  of its `unset GATE_CAUSE` line; the block's two other arms passed on that run (PINNED 2026-12-23).
- seen-red — `run-gates evidence` — red `facf0c1c33` — green `facf0c1c33` — the fixture runner's `unset GATE_CAUSE` replaced by `:`; the arm's excerpt run alone, the suite itself not run

Owed to the close: the `GATE_CAUSE` arm of `tools/run-gates/run-gates.evidence.test.sh` observed RED on that
staged break and GREEN restored, as a seen-red line. The whole run of the `run-gates evidence` suite waits for
the owner's typed opt-in. S3, the daily held job's green, is read after the landing.
