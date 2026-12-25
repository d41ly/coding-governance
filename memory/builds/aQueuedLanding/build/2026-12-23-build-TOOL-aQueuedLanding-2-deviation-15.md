# TOOL-aQueuedLanding-2 deviation 15 — a replayed filing whose severity or KEEP row is not held is refused

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-1 [4. Design / Current code]
- **Hand-off:** spec-to-code
- **Before:** a second filing of the same key answers `exists`, whatever `--sev` and `--keep` it supplies
- **After:** `exists` is printed only where the filed ask's rows in that file hold the level and reason supplied and any `--keep`; else exit 2 names the ask id and each row that was not written; an identical replay is still `exists`
- **Cause:** review finding
- **Reason:** the key leaves both out, so a caller was told the ask exists while its row was dropped
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md item M5, tools/memory-tree/gov_record.py#write_new_ask
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
