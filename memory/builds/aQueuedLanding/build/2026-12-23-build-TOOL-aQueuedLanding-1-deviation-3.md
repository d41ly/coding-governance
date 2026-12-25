# TOOL-aQueuedLanding-1 deviation 3 — two helper functions the inventory does not list

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-2 [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** five functions
- **After:** seven: remove_landing_ticket is the drop the EXIT trap calls, and print_utc spells an epoch as a UTC time in six places
- **Cause:** builder discovery
- **Reason:** the trap needs one name to call, and the time format would be spelled six times
- **Evidence:** tools/push-main.sh#remove_landing_ticket, tools/push-main.sh#print_utc
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
