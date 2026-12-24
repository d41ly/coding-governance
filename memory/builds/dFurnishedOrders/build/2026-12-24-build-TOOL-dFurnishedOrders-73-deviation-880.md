# TOOL-dFurnishedOrders-73 deviation 880 — the spec-token waiver ledger gains rows for the guards hits this unit's two guards leave on other builds' live specs

**Serves:** deviation TOOL-dFurnishedOrders-73

- **Departs from:** TOOL-dRetiredFork-20@rev-2 [spec-token waivers]
- **Hand-off:** spec-to-code
- **Before:** `memory/project/spec-token-waivers.txt` is shrink-only: a row may leave and none may be added, so a new `[guards]` hit is cured in the spec that makes it.
- **After:** the ledger gains one row for each key of the widen record named in Evidence, each a `[guards]` hit on a live spec of aOrientedCast or aScoutedSeam.
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-73 §8 F2 picked (a), a waived and asked row for each reached spec of another build. It refused (b), the leg added to each spec, because the README refuses this build a write to another build's spec, and (c), the guards left as they are, because the two suites would then read files their guards do not see.
- **Evidence:** `memory/builds/dFurnishedOrders/build/2026-12-24-build-TOOL-dFurnishedOrders-73-widen-67.md`, and `tools/check-spec-tokens.py#derive_guarded_legs`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded, citing ER:388 as TOOL-dFurnishedOrders-73 §8 F2 records
- **Follow-through:** ask TOOL-dFurnishedOrders-69
- **Caused-by:** TOOL-dFurnishedOrders-73
- **Bound:** spec-token-waivers shrink-only count — this build may not write another build's spec
- **Tier:** middle
- **Surface:** memory/project/spec-token-waivers.txt
- **Made-by:** owner
- **Origin:** written
