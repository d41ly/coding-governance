# TOOL-aHonedEdge-4 deviation 13 — the two tasks of a build also name two clones

**Serves:** deviation TOOL-aHonedEdge-4

- **Departs from:** `TOOL-aHonedEdge-4@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the two tasks of one build differ in the files listed and in the insert, and in nothing else
- **After:** they also differ in the path of the clone in their first line, since each look has a clone of its own
- **Cause:** builder discovery
- **Reason:** render_task puts the clone's path into the task it renders
- **Evidence:** tools/improve/improve.py#render_task
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-4
- **Made-by:** lease-aHonedEdge
- **Origin:** written
