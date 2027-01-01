# TOOL-aHonedEdge-14 deviation 26 — the printed command names the staged files alone

**Serves:** deviation TOOL-aHonedEdge-14

- **Departs from:** `TOOL-aHonedEdge-14@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** a refused drop prints git restore --staged with every file of the batch
- **After:** it prints the files that hold a staged change, a rename as both its names
- **Cause:** builder discovery
- **Reason:** a batch can add a file that was never staged, and git then refuses the whole command, so the way out would not work
- **Evidence:** tools/improve/improve.py#run_drop
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-14
- **Made-by:** owner
- **Origin:** written
