# TOOL-aHonedEdge-12 deviation 21 — the ask of a gate batch taken back is unstaged

**Serves:** deviation TOOL-aHonedEdge-12

- **Departs from:** `TOOL-aHonedEdge-12@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** run_apply files the ask through write_waiting_batch, and nothing is staged
- **After:** run_apply takes the build's BACKLOG.md out of the index again, after write_waiting_batch
- **Cause:** builder discovery
- **Reason:** the ask's door stages the file it writes, so AC3's empty index would hold BACKLOG.md; the index was empty before, by row 3
- **Evidence:** tools/improve/improve.py#run_apply
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aHonedEdge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aHonedEdge-12
- **Made-by:** lease-aHonedEdge
- **Origin:** written
