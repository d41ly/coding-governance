# TOOL-aQueuedLanding-2 deviation 24 — the two plants print 25 and 24 cases

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-2 [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC7 pins 23 cases for `ask-door`, three of them a refused replay, and 19 for `override-reds`
- **After:** `ask-door` prints 25 cases, five of them a refused replay whose printed remedy is applied and parsed again, and `override-reds` prints 24; the suite asserts both counts, and its floor stays 929 because no assertion of the suite itself was added
- **Cause:** review finding
- **Reason:** the fixes of items H1 and M3 owe their cases in those plants
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md items H1 and M3, tools/memory-tree/check-memory-hygiene.test.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
