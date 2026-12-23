# TOOL-dSteadyHold-6 deviation 23 — the codebase map's symbols are regenerated outside Files touched

**Serves:** deviation TOOL-dSteadyHold-6

- **Departs from:** `TOOL-dSteadyHold-6@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists the two runlog files alone
- **After:** the pass commit also carries the regenerated symbols.json of the codebase map
- **Cause:** builder discovery
- **Reason:** the pass adds two functions to the suite, and the pre-commit hook refuses a map that does not hold them
- **Evidence:** tools/runlog/selftest.py#render_wall
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-6
- **Made-by:** lease-dSteadyHold
- **Origin:** written
