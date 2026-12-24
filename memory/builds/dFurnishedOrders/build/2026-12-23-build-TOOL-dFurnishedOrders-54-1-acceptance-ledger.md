# TOOL-dFurnishedOrders-54 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-54
**Caused-by:** TOOL-dFurnishedOrders-54

The pass wrote no code: every scope item is held as landed by `TOOL-dFurnishedOrders-52`, or settled with none. No merge bar, no self-test suite and no gate leg was run by it. The observations are one `python -B -c` probe on node a, 2026-12-23, over a scratch clone of the pass's base `2bbb5dbcc0` under `%TEMP%`; it imported the clone's `tools/govkit/selftest.py`, called `derive_guard_misses` over the arguments each line names, and left the clone clean. The set of `derive_apply_inputs` was not empty and held `tools/process-monitor/`. OWED at the close, not run: the gates of the spec's section 7. The spec declares no new arm, so no RED-first observation is owed.

**Evidences:** TOOL-dFurnishedOrders-54
- AC1 — `derive_guard_misses` — over the landed guard, and over a copy whose `{prefix}/process-monitor/` row has no trailing slash, it answered the empty list; over a copy without that row it answered `tools/process-monitor/` alone, and the clone's `tools/gate-legs.json`, read again after the call, still held the row.
- AC2 — `derive_guard_misses` — with an untracked file under `tools/scratch-kit/` in the clone, handed that directory and `tools/no-such-kit/`, which does not exist, it answered `tools/scratch-kit/` alone over the landed guard and the empty list over a copy with a `{prefix}/scratch-kit/` row added. `git grep -n -E "legs-for|read_legs_for" -- tools/govkit/selftest.py` printed nothing.
- AC3 — `load_catalog_module` — with `tools/run-gates/precommit.py` taken out of the clone, `derive_guard_misses` raised `LookupError` with that file's path and `does not exist`, and returned no list.
