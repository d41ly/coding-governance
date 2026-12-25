# TOOL-aQueuedLanding-1 deviation 20 — a failed read neither ends a wait nor ends the drop in silence

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-2 [4. Design / The take, Where it is called]
- **Hand-off:** spec-to-code
- **Before:** a read that fails takes S6's exit on every poll, and the drop at the exit acts on the ticket this process last read
- **After:** once a live ticket of another holder was seen, a failed read is one more poll until the wait ends at exit 6; where the last read failed, the drop reads the ticket once more, and prints `not dropped` where that fails too
- **Cause:** review finding
- **Reason:** one failed read in a wait of hours let the waiter land over a live ticket, and a finished landing left its ticket behind with no line
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md item M2 and M3, tools/push-main.sh#run_ticket_take, tools/push-main.sh#remove_landing_ticket
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
