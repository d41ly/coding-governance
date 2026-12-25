# TOOL-aQueuedLanding-2 deviation 16 — the ask-door plant prints 23 cases, not the count before this unit

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-1 [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC7 has `ask-door` print the case count it printed when the spec was written, 20
- **After:** it prints 23 cases, the three added replays each a refusal, and the suite asserts 23; `override-reds` prints 19 and the suite asserts that count too
- **Cause:** review finding
- **Reason:** the fix of item M5 owes its cases in that plant, and the fix of item L2 asserts the count of the other
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md items M5 and L2, tools/memory-tree/check-memory-hygiene.test.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
