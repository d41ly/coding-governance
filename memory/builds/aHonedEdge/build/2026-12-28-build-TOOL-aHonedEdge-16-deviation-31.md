# TOOL-aHonedEdge-16 deviation 31 — the runbook also said that the default starts commands

**Serves:** deviation TOOL-aHonedEdge-16

- **Departs from:** `TOOL-aHonedEdge-16@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** Files touched names six files and no runbook
- **After:** WIRE-INTO-PROJECT.md says that measure.py starts a command only under --order aimed
- **Cause:** builder discovery
- **Reason:** its entry for the kit told a reader that --budget 0 is what keeps the commands from starting, which the new default makes false
- **Evidence:** tools/improve/measure.py#measure_range
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-16
- **Made-by:** owner
- **Origin:** written
