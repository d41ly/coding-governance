# TOOL-dSteadyHold-9 deviation 38 — the refusal comes from check_budgets, not read_cap_home

**Serves:** deviation TOOL-dSteadyHold-9

- **Departs from:** `TOOL-dSteadyHold-9@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** budgets.read_cap_home refuses a cap with no census row
- **After:** no code follows from it; the refusal the log prints is check_budgets' problem, reached through validate
- **Cause:** builder discovery
- **Reason:** read_cap_home is the reader of the budgets.py home verb, which no mirror case runs
- **Evidence:** tools/policy/budgets.py#check_budgets
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-9
- **Made-by:** lease-dSteadyHold
- **Origin:** written
