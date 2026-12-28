# TOOL-aHonedEdge-3 deviation 10 — two more printed steps before a batch lands

**Serves:** deviation TOOL-aHonedEdge-3

- **Departs from:** `TOOL-aHonedEdge-3@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** settle prints for each unit its dispatch line, its apply line and the subject and trailers of its commit
- **After:** it also prints a records commit of the run-state file between the dispatch and the apply, and for the second unit a brief line that names the improver's task
- **Cause:** builder discovery
- **Reason:** --dispatch stages its row, so --apply would refuse the index it finds, and the brief-recorded leg refuses a CLOSED unit with no brief row
- **Evidence:** tools/improve/improve.py#render_steps
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-3
- **Made-by:** lease-aHonedEdge
- **Origin:** written
