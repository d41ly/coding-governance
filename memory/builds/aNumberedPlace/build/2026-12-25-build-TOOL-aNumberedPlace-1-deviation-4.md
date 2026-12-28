# TOOL-aNumberedPlace-1 deviation 4 — the blocker is recorded before the second read of a listing

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [4. Design / The take]
- **Hand-off:** spec-to-code
- **Before:** step 4 reads the listing again at once, before `who` is changed, when the object of a place did not come
- **After:** what blocks the landing is recorded first. A listing that shows the ticket free, and nobody ahead but a place that did not come, clears the blocker recorded earlier unless that place is the blocker
- **Cause:** review finding
- **Reason:** a second read that failed ended the wait although the first had seen a live ticket of another holder
- **Evidence:** tools/push-main.sh#run_ticket_take; row 104 of tools/push-main.test.sh fails over the lander at 2f2e70435d and passes over this one (DERIVED from the builder's scratch run)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
