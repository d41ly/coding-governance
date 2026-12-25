# TOOL-aQueuedLanding-2 deviation 22 — a whole bar at HEAD that was not green owes the whole bar

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-2 [4. Design / Reading the ledger]
- **Hand-off:** spec-to-code
- **Before:** a whole bar judged HEAD where its record holds the verdict GREEN, RED or HOST, S3 files nothing where such a bar left no leg red, and the ask says that the whole bar is owed only where no whole bar judged HEAD
- **After:** check_bar_judged returns the verdict of every whole bar that still has a full row at HEAD; nothing is filed only where that set is not empty, each verdict is GREEN and no row is red; under a RED or HOST one the ask says `A whole bar at that commit was not green, so the whole bar is owed.`, also beside a red leg the ledger still lists; the function names one more shape that can ask for too little, a bar at HEAD whose rows were all written over or whose run the wall cut, beside another that was GREEN
- **Cause:** review finding
- **Reason:** the ledger keeps one row for each leg, so a RED bar can leave no red row: a later run writes over it, or the leg's worker died and never wrote one, and the override then said that no red is owed
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md item H1, tools/memory-tree/build_records.py#check_bar_judged, tools/memory-tree/build_records.py#write_owed_ask
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
