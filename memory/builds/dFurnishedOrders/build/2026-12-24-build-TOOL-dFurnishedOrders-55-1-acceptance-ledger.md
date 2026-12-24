# TOOL-dFurnishedOrders-55 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-55
**Caused-by:** TOOL-dFurnishedOrders-55

One line moved, in the loop behind the two `[dFO-52 AC6]` cases of `tools/govkit/selftest.py#check_selftest_guard_inputs`: their rows leave out what `derive_glob_rows(guard)` answers. No merge bar, no self-test suite and no gate leg was run by this pass. The observations are `python -B` probes on node a, 2026-12-24, over a scratch clone of the pass's base `bf636f0740` under `%TEMP%`, with `tools/govkit/__pycache__` deleted before each; the arm was called alone, outside its suite, run-gates' `regen.py` loaded first. The probe also saw the staged break of section 7 red over the suite as landed. OWED at the close, not run: the gates of the spec's section 7, and the seen-red line of the arm that section declares.

**Evidences:** TOOL-dFurnishedOrders-55
- AC1 — `check_selftest_guard_inputs` — with `{prefix}/process-monitor/*.py` added beside the home row of the clone's `govkit selftest` guard, the arm printed `guard coverage: unevaluated {prefix}/process-monitor/*.py` right under its coverage line and no `FAIL` line; over the guard as cloned it printed no unevaluated line and no `FAIL` line. The suite as landed, over the same added row, printed the same unevaluated line and failed both `[dFO-52 AC6]` cases.
- AC2 — `derive_guard_misses` — over the set of `derive_apply_inputs`, which was not empty, and a copy of the guard whose `{prefix}/process-monitor/` row is `{prefix}/process-monitor/*.py`, it answered `tools/process-monitor/` alone, and `derive_glob_rows` over the same copy answered that row alone; over the guard as landed both answered the empty list.
