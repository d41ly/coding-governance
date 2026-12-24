# TOOL-dFurnishedOrders-53 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-53
**Caused-by:** TOOL-dFurnishedOrders-53

No merge bar, no self-test suite and no gate leg was run by this pass, and it moved no code. The observations are `python -B` probes over a scratch clone of `2bbb5dbcc0`, the commit this pass started from, under `%TEMP%`, on node a, 2026-12-23. Nothing under `tools/` differs between that commit and `27ef06cc6e`. Each probe imported the suite and called its functions; no arm of the suite was called. OWED at the close: the gates of the spec's section 7, and the `govkit selftest` leg, which re-runs the landed `[dFO-48 AC6]` case. No arm is added, so no RED-first observation is owed.

**Evidences:** TOOL-dFurnishedOrders-53
- AC1 — `derive_guard_misses` — over the set of `derive_apply_inputs` and the guard without `{prefix}/process-monitor/`, the answer was `tools/process-monitor/` alone, with its slash, and that guard still held `{prefix}/process-monitor/kit.toml`; over the guard as landed it was empty. With the clone's `tools/run-gates/precommit.py` given the clause for a guard under a path ending in `/`, the first call answered nothing, and with the file restored it named the home again. S1 and S2 are observed by it, and both were held.
- AC2 — `derive_guard_misses` — over `tools/roles/` and `tools/roles/kit.toml` with `{prefix}/roles/` as the whole guard, the answer was empty; with an empty guard it named both paths, and with a match that answers for an equal path alone it named `tools/roles/kit.toml`. S3 is observed by it, and it was held.
