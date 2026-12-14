# TOOL-dEarlyRed-9 deviation 17 — arm 7c's fixture factored into a factory its three cases share

**Serves:** deviation TOOL-dEarlyRed-9

- **Departs from:** `TOOL-dEarlyRed-9@rev-1` [§2 S9, §4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** S9 adds one arm to run-gates.test.sh and the Inventory names three new functions, all in attr_cache.py
- **After:** the arm is a third case of 7c, and 7c's fixture setup, copied once by TOOL-dEarlyRed-8, is now the suite functions build_cache_fixture and add_cache_b that all three cases call
- **Cause:** builder discovery
- **Reason:** a third copy of 7c's fixture would break the charter's reuse rule, which wants a factory at a kind's second instance. The two existing cases build the same fixture with the leg script and leg name passed in, so their assertions are unchanged
- **Evidence:** `tools/run-gates/run-gates.test.sh#build_cache_fixture`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-9
- **Made-by:** lease-dEarlyRed
