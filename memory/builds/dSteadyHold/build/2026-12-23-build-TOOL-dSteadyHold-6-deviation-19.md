# TOOL-dSteadyHold-6 deviation 19 — the population arm graded no wall token, and now does

**Serves:** deviation TOOL-dSteadyHold-6

- **Departs from:** `TOOL-dSteadyHold-6@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 says the population arm grades every time-class token against the fixture's public times
- **After:** check_record_times gains a wall clause, over the rendered wall forms of the public differences, where it had graded utc and duration tokens alone
- **Cause:** builder discovery
- **Reason:** without the clause AC4's red case, a wall equal to no difference of two public times, would pass
- **Evidence:** tools/runlog/selftest.py#check_record_times
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-6
- **Made-by:** lease-dSteadyHold
- **Origin:** written
