# TOOL-dFurnishedOrders-36 deviation 684 — the suite no longer spells the second key as a quoted object key

**Serves:** deviation TOOL-dFurnishedOrders-36

- **Departs from:** `TOOL-dFurnishedOrders-36@rev-2` [goal]
- **Hand-off:** spec-to-code
- **Before:** The goal cites the build-harness suite by line, spelling both retired keys as quoted object keys, and calls the source-mode receipt of gov a coming one
- **After:** The suite spells the first key so and reaches the second through a loop variable, and gov tracks its source-mode receipt; the arm writes a suite spelling both keys, as AC1 has it
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-4 took the second key's rows out of that suite, and the receipt landed after the spec base
- **Evidence:** `tools/govkit/selftest.py#check_retired_args_step`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-36
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
