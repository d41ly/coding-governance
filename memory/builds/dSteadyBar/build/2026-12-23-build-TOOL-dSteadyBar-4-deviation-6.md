# TOOL-dSteadyBar-4 deviation 6 — no arm of the spec reds when the trees are left out of the foreign census

**Serves:** deviation TOOL-dSteadyBar-4

- **Departs from:** `TOOL-dSteadyBar-4@rev-1` [6. Acceptance criteria, AC2]
- **Hand-off:** spec-to-code
- **Before:** test_turnstile_run has four checks, and only a driver's reading of census.tsv sees S2
- **After:** test_turnstile_run has a fifth check: at the ticks that show the leg's ticket, the roots cell names no process of the leg
- **Cause:** builder discovery
- **Reason:** with the trees taken out of own, the four checks all passed, so the selftest could not see S2 break
- **Evidence:** tools/run-gates/measure_legs.py#test_turnstile_run
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-4
- **Made-by:** lease-dSteadyBar
- **Origin:** written
