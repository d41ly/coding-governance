# TOOL-aQueuedLanding-2 deviation 23 — a refused replay names the filed row to edit

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-2 [4. Design / The KEEP row]
- **Hand-off:** spec-to-code
- **Before:** a replay whose rows are not held exits 2 and names the ask id and each row that was not written
- **After:** it also names the way to write each: where the ask has a row of the same class in that file, severity or status, that row is printed and the caller is told to edit it to the new one; `write by hand` is said only where the ask has none of that class
- **Cause:** review finding
- **Reason:** a second row of one class on one ask is verdict V4 of the backlog check, so the old advice turned memory hygiene red once followed
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md item M3, tools/memory-tree/gov_record.py#write_new_ask, tools/memory-tree/backlog.py#parse_file
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
