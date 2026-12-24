# TOOL-dSteadyHold-9 deviation 34 — two census rows are seeded, one per budget the census lacks

**Serves:** deviation TOOL-dSteadyHold-9

- **Departs from:** `TOOL-dSteadyHold-9@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S1 writes one census row, naming BIG_FILE
- **After:** GUARD_CAPS holds two rows, BIG_FILE and small.md
- **Cause:** builder discovery
- **Reason:** GUARD_POLICY also sets small.md, which the shipped census does not hold: with BIG_FILE's row alone the policy file still does not validate, on the next line
- **Evidence:** tools/policy/check_policy.py#GUARD_CAPS
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-9
- **Made-by:** lease-dSteadyHold
- **Origin:** written
