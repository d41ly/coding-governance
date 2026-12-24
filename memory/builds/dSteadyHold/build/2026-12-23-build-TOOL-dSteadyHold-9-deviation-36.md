# TOOL-dSteadyHold-9 deviation 36 — a check that the render holds the policy file's cap makes AC1's red condition real

**Serves:** deviation TOOL-dSteadyHold-9

- **Departs from:** `TOOL-dSteadyHold-9@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC1 reds when the census row is left out, AC2 counts two checks, and section 7 says no arm is new
- **After:** each mirror case has one more check, that the render holds BIG_FILE's budget at 100, seen red with no row and with one row
- **Cause:** builder discovery
- **Reason:** with presets.py copied, the write exits 0 with no census row, rendering the last valid revision, so the row committed check alone could not red
- **Evidence:** tools/policy/check_policy.py#run_guard_case
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-9
- **Made-by:** lease-dSteadyHold
- **Origin:** written
