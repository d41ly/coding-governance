# TOOL-aQueuedLanding-1 deviation 25 — a failed read counts the last holder only until that holder's own expiry

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-3 [4. Design / The take]
- **Hand-off:** spec-to-code
- **Before:** step 2 and S6: once a live ticket of another holder was seen, a failed read never ends the wait; the holder counts as holding on until a read answers or the wait ends at exit 6
- **After:** the holder last seen counts only while the expiry read with it is ahead of now; past it a failed read takes S6's exit, the `landing without one` line, as a failed first read does
- **Cause:** review finding
- **Reason:** the spec's form kept a ticket alive that the waiter knew had expired, and then refused the landing at exit 6 for it
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md item M1, tools/push-main.sh#run_ticket_take
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
