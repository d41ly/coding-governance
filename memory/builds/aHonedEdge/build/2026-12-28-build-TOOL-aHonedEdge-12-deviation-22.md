# TOOL-aHonedEdge-12 deviation 22 — the short bound is the sleeping stub's alone

**Serves:** deviation TOOL-aHonedEdge-12

- **Departs from:** `TOOL-aHonedEdge-12@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** IMPROVE_BOUND is 1 in the subshell of all three stubs
- **After:** it is 1 for the stub that sleeps and 120 for the crash and the refusal
- **Cause:** builder discovery
- **Reason:** on a loaded machine a python start can pass one second, and the arm of the crash or the refusal would then read the line of a fired bound
- **Evidence:** tools/unattended/unattended.test.sh#run_ah12_stub
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-12
- **Made-by:** lease-aHonedEdge
- **Origin:** written
