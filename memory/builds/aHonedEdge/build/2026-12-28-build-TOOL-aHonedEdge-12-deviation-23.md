# TOOL-aHonedEdge-12 deviation 23 — the refusal of a missing patch id names the state file

**Serves:** deviation TOOL-aHonedEdge-12

- **Departs from:** `TOOL-aHonedEdge-12@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the second refusal of row 5 reads as today, and today it opens with the work directory
- **After:** it keeps its words and opens with the path of the state file
- **Cause:** builder discovery
- **Reason:** the batches no longer lie in the work directory, so the old subject would send a reader to a place that never held them
- **Evidence:** tools/improve/improve.py#run_apply
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-12
- **Made-by:** lease-aHonedEdge
- **Origin:** written
