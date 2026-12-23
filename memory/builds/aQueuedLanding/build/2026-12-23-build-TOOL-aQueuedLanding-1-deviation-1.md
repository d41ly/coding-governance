# TOOL-aQueuedLanding-1 deviation 1 — a ticket that moved between its listing and its fetch is read again

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-2 [4. Design / The take]
- **Hand-off:** spec-to-code
- **Before:** a tip is fetched by the ref's name, and a read that fails takes S6's exit
- **After:** where the fetch does not bring the tip the listing named, the ref is listed again, and only the same tip missing twice is a failed read
- **Cause:** builder discovery
- **Reason:** a holder that drops its ticket between a waiter's listing and its fetch makes the fetch fail, and that is the moment a waiter polls for, so the rule as written lands the waiter without a ticket when its turn comes
- **Evidence:** tools/push-main.sh#read_landing_ticket
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
