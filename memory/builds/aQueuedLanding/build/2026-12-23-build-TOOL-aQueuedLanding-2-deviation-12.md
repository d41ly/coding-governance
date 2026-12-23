# TOOL-aQueuedLanding-2 deviation 12 — a bar judged HEAD only where a whole bar finished there

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-1 [4. Design / Reading the ledger]
- **Hand-off:** spec-to-code
- **Before:** a bar judged HEAD where some row's head is HEAD and its run id opens with neither `pass-` nor `pay-`
- **After:** a bar judged HEAD where a row at HEAD has ledger field 7 at `1`, its run id opens with neither prefix, and the record of that run holds the verdict GREEN, RED or HOST and no `wall_breach`; anything missing says the whole bar is owed
- **Cause:** review finding
- **Reason:** one row proves its own leg alone, so a scoped run, a dirty or moved tree and a bar its wall cut each read as a whole bar and an override said that nothing was owed
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md item H2, tools/memory-tree/build_records.py#check_bar_judged
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
