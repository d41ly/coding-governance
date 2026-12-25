# TOOL-aQueuedLanding-2 deviation 14 — the NOT FILED line ends in a whole command, or in the text alone

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-1 [4. Design / What is printed]
- **Hand-off:** spec-to-code
- **Before:** the third form ends in `file it with gov_record.py new ask: <text>` for every way the filing can fail
- **After:** it ends in the complete command, rendered from the one argument list the filing was handed; in a tree that keeps its asks in shards it says to file the text in the tree's own backlog and offers no command; before the list exists it names the flags owed
- **Cause:** review finding
- **Reason:** the old line was refused by the door it named, and a retyped accept clause gave the ask another key
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md item L1, tools/memory-tree/build_records.py#write_owed_ask
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
