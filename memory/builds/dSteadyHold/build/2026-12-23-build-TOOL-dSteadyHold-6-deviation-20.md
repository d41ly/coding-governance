# TOOL-dSteadyHold-6 deviation 20 — the AC4 fixture's act row carries the other session id

**Serves:** deviation TOOL-dSteadyHold-6

- **Departs from:** `TOOL-dSteadyHold-6@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S2 passes the acts table of one row as test_schema_acts_act_key does, whose session cell is FX_SID
- **After:** the row carries FX_SID_B, through one build_acts_table helper all three renders call
- **Cause:** builder discovery
- **Reason:** FX_SID is one of the four intruders the same arm asserts reach the file nowhere
- **Evidence:** tools/runlog/selftest.py#build_acts_table
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-6
- **Made-by:** lease-dSteadyHold
- **Origin:** written
