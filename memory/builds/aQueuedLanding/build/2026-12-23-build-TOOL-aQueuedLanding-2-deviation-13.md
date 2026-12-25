# TOOL-aQueuedLanding-2 deviation 13 — the approximation could ask for too little

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-1 [5. Production-readiness checklist]
- **Hand-off:** spec-to-code
- **Before:** the risks line says that a stale red and a bar answered from the cache both ask for too much and never too little
- **After:** with the rule of deviation 12 the four ways the review names ask for the whole bar; a run handed another manifest under GATE_FULL, and a leg a whole bar held back, can still ask for too little, and the function says so
- **Cause:** review finding
- **Reason:** the sentence was false when written, since a scoped run with no red row filed nothing
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md item H2, tools/memory-tree/build_records.py#check_bar_judged
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
