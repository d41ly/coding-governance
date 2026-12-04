# TOOL-aLoweredFloor-5 — acceptance ledger

**Serves:** journal TOOL-aLoweredFloor-5
**Caused-by:** TOOL-aLoweredFloor-5

No merge bar, no self-test suite, no pass leg and no `--selftest` ran in this pass. The criteria
were observed on node a, under an agent with `CLAUDECODE=1` in its environment, by running the
counter's own CLI over scratch ceilings files under the session scratchpad. The old side of each
comparison is the counter at `d6688718`, blob `3695d7d7`, written out with `git show` beside copies
of `legacy_ledger.py` and `coverage_join.py`. Where a criterion needs the counter's self-test, the
real ceilings file or the bar (AC1, AC5, AC6), its line says what a direct check observed and that
the run itself is owed to the close.

**Evidences:** TOOL-aLoweredFloor-5
- AC1 — `PASS (6 assertions)` — OWED to the close: the counter's `--selftest` is not a builder's to
  run, and neither is its staged red. Observed instead: the sixth assertion runs the same script
  over the same one-row file with the same two assignments as AC2's commands, and AC2's line below
  holds both sides. With the third pattern at `CLAUDE*` that child printed the `ok gamma` line and
  exited 0, which the assertion accepts. With the pattern at `CLAUDE_*`, in the base blob, it
  printed the stale red and exited 1, which the assertion answers with its `SELFTEST FAIL` line
  naming the agent marker. `bash -n` read the edited file clean.
- AC2 — `fork-count: ok gamma · measured 5 · ceiling 5 · base 5` — the criterion's three commands
  printed that line after the calibration line, then `1 passed · 0 red · 0 skipped`, and exited 0.
  The same file through the base blob printed
  `fork-count: RED gamma · STALE ceiling 5 is more than 3 above the measured 0` and exited 1.
- AC3 — `cmp` — the criterion's commands printed `old 1`, `new 1`, `agent 1`, then `2`, and neither
  `cmp` printed a difference. The three outputs are byte-identical and are the block below.
- AC4 — `grep -c 'CLAUDECODE' tools/gate-lint/README.md` — it printed 1. The line is 331, inside
  the `## fork-count.sh` section that opens at 314 and whose next heading is at 346, and the sentence names the
  three families, the marker and the session ids.
- AC5 — `fork-count: ok check-unattended` — OWED to the main loop and PARKED by the spec's F1,
  resolved (b). The before-run of the real ceilings file is the main loop's, and so is the
  after-run. The probe record `2026-12-02-build-TOOL-aLoweredFloor-5-1-probe.md` holds the run with
  the marker absent at the base: `check-unattended` measured 834 against `ceiling 809`, and
  `7 passed · 1 red · 0 skipped`. The row is the owner's.
- AC6 — `spawn budget (forks per hot entrypoint)` — OWED to the close and PARKED by the spec's F1,
  resolved (b): the bar is the main loop's, and the leg stays red on the over-ceiling row until the
  owner disposes it.
- arm — the sixth assertion of `run_selftest` in `tools/gate-lint/fork-count.sh` is unrun. Its
  RED-first observation, on a scratch copy with the third pattern put back to `CLAUDE_*`, is owed
  to the close.

## AC3's three outputs

`old.out`, from the base blob with the marker unset. `new.out`, from the changed counter with the
marker unset. `agent.out`, from the changed counter with `CLAUDECODE=1`. Each holds these bytes:

```
fork-count: calibrated — the specimen's 5 fork(s) counted exactly
fork-count: ok within · measured 5 · ceiling 5 · base 5
fork-count: RED over · measured 5 · ceiling 3 · delta +2 · base 3 — the sites the most forked subshells first traced at:
    5 :1
fork-count:   a site that grew by one can tie below these ten: run --only over --sites here and at the parent, and diff the two
fork-count: RED stale · STALE ceiling 9 is more than 3 above the measured 5 — lower the row to 5, a saving nobody banked is a regrowth nobody sees
fork-count: 1 passed · 2 red · 0 skipped — a skipped row is not a pass
```

## The leg run alone, before and after

Owed to the main loop: the leg's argv over the real ceilings file is a gate run. Its before-output
under an agent and its after-output are appended here by the close.

## 2026-12-04 — the selftest assertion, run by the main loop

The owner typed `slow suites: all` on 2026-12-04. The main loop ran
`bash tools/gate-lint/fork-count.sh --selftest` on node a at `eebc2fc92`, with no change to
`fork-count.sh` since the unit's commit. It exited 0 in 2.6 s and printed `PASS (6 assertions)`,
ending `a row that stops under the agent marker counted its 5 forks`, which is S2's assertion.
AC5 and AC6 stay parked as the spec's §8 F1 records; the ceiling they name was widened by the owner
on 2026-12-03 (`2026-12-03-build-TOOL-aLoweredFloor-5-widen-1`).
