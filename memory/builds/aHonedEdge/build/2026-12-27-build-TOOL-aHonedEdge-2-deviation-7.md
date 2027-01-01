# TOOL-aHonedEdge-2 deviation 7 — a planted file whose reason moves from run to run

**Serves:** deviation TOOL-aHonedEdge-2

- **Departs from:** `TOOL-aHonedEdge-2@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** no file of the planted range gives a reason with a colon, so AC5 could not red where a reason keeps its tail
- **After:** the range holds one file more, moody.py, whose base prints its process id and whose head does not
- **Cause:** builder discovery
- **Reason:** the arm for AC5 would pass by finding nothing to cut
- **Evidence:** tools/improve/selftest.py#SETUP
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-2
- **Made-by:** lease-aHonedEdge
- **Origin:** written
