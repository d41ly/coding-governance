# TOOL-aHonedEdge-13 deviation 24 — the dead definition of the fixture has another name

**Serves:** deviation TOOL-aHonedEdge-13

- **Departs from:** `TOOL-aHonedEdge-13@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** check_spares.py holds a definition idle_rows, and the plant a dead definition of a gate takes it out
- **After:** the definition is called spare_rows; idle_limit, Kind and Idle are as written
- **Cause:** builder discovery
- **Reason:** the range limits of the same suite wants idle_rows of spare.py to stand once in the tracked text, so a second one would turn that arm red
- **Evidence:** tools/improve/selftest.py#OVER
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-13
- **Made-by:** owner
- **Origin:** written
