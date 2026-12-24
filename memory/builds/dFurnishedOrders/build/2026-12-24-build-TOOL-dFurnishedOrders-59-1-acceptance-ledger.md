# TOOL-dFurnishedOrders-59 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-59
**Caused-by:** TOOL-dFurnishedOrders-59

One case was added to the loop over edited guards in `tools/govkit/selftest.py#check_selftest_guard_inputs`, and the count in its docstring moved with it. No merge bar, no self-test suite and no gate leg was run by this pass. The observations are `python -B` probes on node a, 2026-12-24, over a scratch clone of the pass's base `2c888dd5ca` under `%TEMP%` holding this pass's `tools/govkit/selftest.py`, with `tools/govkit/__pycache__` deleted before each; the arm was called alone, outside its suite, run-gates' `regen.py` loaded first. Each probe read `tools/roles/` and `tools/roles/kit.toml` in the set of `derive_apply_inputs` before it called the arm. OWED at the close, not run: the gates of the spec's section 7, and the seen-red line of the arm that section declares.

**Evidences:** TOOL-dFurnishedOrders-59
- AC1 — `check_selftest_guard_inputs` — it printed an `ok` line holding `with a home's row replaced by the row of a file below it` and no `FAIL` line; over the suite of the base it printed no line holding that text. `derive_guard_misses` over `tools/roles/` and `tools/roles/kit.toml` with `{prefix}/roles/` as the whole guard answered the empty list. S1, S3 and S5 are observed by it, S5 held.
- AC2 — `check_guard_trips` — with the clone's `tools/run-gates/precommit.py` given a clause that also answers true for a guard under a path ending in `/`, the case printed `FAIL` with an empty answer. Beside it failed the landed process-monitor cases alone: `[dFO-48 AC6]` without a kit's home row, and the glob case of `[dFO-52 AC6]`. S4 is observed by it.
- AC3 — `check_selftest_guard_inputs` — with the match restored and the clone's suite edited so the case takes the `{prefix}/roles/` row out and plants nothing, the case alone printed `FAIL`, naming `tools/roles/` and `tools/roles/kit.toml`. S2 is observed by it with AC1.
