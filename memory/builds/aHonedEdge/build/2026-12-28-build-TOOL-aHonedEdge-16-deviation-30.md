# TOOL-aHonedEdge-16 deviation 30 — the stand-in that no command may reach stands in run_step

**Serves:** deviation TOOL-aHonedEdge-16

- **Departs from:** `TOOL-aHonedEdge-16@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the arm for S1 in check_openings replaces prove.measure_command around its one open
- **After:** run_step replaces it around every open and hands back the calls as measured, and check_openings reads them
- **Cause:** builder discovery
- **Reason:** with the value aimed put back, the later open of the case merged reached the real measure_command and ended check_openings in a KeyError, which the spec rules out
- **Evidence:** tools/improve/selftest.py#run_step
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-16
- **Made-by:** owner
- **Origin:** written
