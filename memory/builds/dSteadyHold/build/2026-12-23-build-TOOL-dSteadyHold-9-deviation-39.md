# TOOL-dSteadyHold-9 deviation 39 — fixture helpers that append a census row already exist

**Serves:** deviation TOOL-dSteadyHold-9

- **Departs from:** `TOOL-dSteadyHold-9@rev-1` [10. Reuse audit]
- **Hand-off:** spec-to-code
- **Before:** no fixture helper writes a census row today
- **After:** GUARD_CAPS is appended through write_edit, in the shape HOME_ROW and EXEMPT_ROW take
- **Cause:** builder discovery
- **Reason:** seed_budget_pin and the budgets-home case each append a planted row to a census copy
- **Evidence:** tools/policy/check_policy.py#seed_budget_pin
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-9
- **Made-by:** lease-dSteadyHold
- **Origin:** written
