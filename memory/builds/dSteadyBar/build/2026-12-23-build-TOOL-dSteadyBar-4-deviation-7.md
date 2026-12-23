# TOOL-dSteadyBar-4 deviation 7 — the private rename form is stricter than the spec's three conditions

**Serves:** deviation TOOL-dSteadyBar-4

- **Departs from:** `TOOL-dSteadyBar-4@rev-1` [4. Design, The rename rule]
- **Hand-off:** spec-to-code
- **Before:** the temp and the destination are os.path.join over a name bound to tempfile.mkdtemp
- **After:** each name must also be bound exactly once, and each joined part must open with literal text and spell no separator, drive or parent step; two more planted sources hold it
- **Cause:** builder discovery
- **Reason:** a join with a parent step, or a rebound directory name, meets the three conditions as written and leaves the made directory, which AC5's red line refuses
- **Evidence:** tools/run-gates/measure_legs.py#check_private_rename
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-4
- **Made-by:** lease-dSteadyBar
- **Origin:** written
