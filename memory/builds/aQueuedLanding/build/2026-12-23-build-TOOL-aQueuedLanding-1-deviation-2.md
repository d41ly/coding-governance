# TOOL-aQueuedLanding-1 deviation 2 — the drop at exit compares the holder as well as the tip

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-2 [4. Design / Where it is called]
- **Hand-off:** spec-to-code
- **Before:** a drop is a deletion under the lease of the tip this process last read or wrote, which cannot remove another holder's ticket
- **After:** the drop first compares the ticket's holder with this landing's, then deletes under that lease
- **Cause:** design defect
- **Reason:** the tip last read may be the ticket of the holder this landing waits for: an attended landing on its second attempt has TICKET_DROP set, and its exit from a wait would delete the live ticket under a lease that matches
- **Evidence:** tools/push-main.sh#remove_landing_ticket
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
