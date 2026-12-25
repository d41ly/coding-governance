# TOOL-aQueuedLanding-1 deviation 26 — a read that fails after a lost write is one more poll where a holder was seen

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-3 [4. Design / The take]
- **Hand-off:** spec-to-code
- **Before:** step 5: where the push fails and the second read fails too, the take ends through S6's exit; step 2 counts a holder as seen only on the path that waits
- **After:** the read inside the lost write is judged where each poll is, so its holder is recorded and its failure is one more poll, with its sleep, while the expiry of a holder seen is ahead; with none seen S6's exit stands. A holder that had dropped its ticket before the lost write still counts until that expiry, so such a wait can end at exit 6 naming it, and the line says that the last read failed
- **Cause:** review finding
- **Reason:** one failed read beside a lost write ended the take over a live ticket, and the landing could then void the other build's prepared merge
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-24-review-TOOL-aQueuedLanding-1-diff-review-round2.md item M2, tools/push-main.sh#run_ticket_take, tools/push-main.sh#write_landing_ticket
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
