# TOOL-dFurnishedOrders-50 deviation 862 — the spec-token waiver ledger gains rows for the guards hits this unit's rows leave on two other builds' live specs

**Serves:** deviation TOOL-dFurnishedOrders-50

- **Departs from:** TOOL-dRetiredFork-20@rev-2 [spec-token waivers]
- **Hand-off:** spec-to-code
- **Before:** `memory/project/spec-token-waivers.txt` is shrink-only: a row may leave and none may be added, so a new `[guards]` hit is cured in the spec that makes it.
- **After:** the ledger gains one row for each key of the widen record named in Evidence, each a `[guards]` hit on a live spec of aOrientedCast or aScoutedSeam, and loses the row keyed to `tools/unattended/`, which no spec produces any more.
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-50 §8 F1 picked (a), a waived and asked row for each other build's spec. It refused (b), a waiver for every reached spec, because a spec of this build can carry the leg itself, and (c), keeping the rows out of the guard, because the selftest would then read files its guard does not see. The README refuses this build a write to another build's spec.
- **Evidence:** `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-50-widen-63.md`, and `tools/govkit/selftest.py#derive_apply_inputs`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded, citing ER:388 as TOOL-dFurnishedOrders-50 §8 F1 records
- **Follow-through:** ask TOOL-dFurnishedOrders-69
- **Caused-by:** TOOL-dFurnishedOrders-50
- **Bound:** spec-token-waivers shrink-only count — this build may not write another build's spec
- **Tier:** middle
- **Surface:** memory/project/spec-token-waivers.txt
- **Made-by:** owner
- **Origin:** written
