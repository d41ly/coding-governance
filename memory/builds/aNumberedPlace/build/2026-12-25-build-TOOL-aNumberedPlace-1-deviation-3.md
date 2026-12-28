# TOOL-aNumberedPlace-1 deviation 3 — a landing that ends its wait without the ticket removes its place too

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [4. Design / The seven details]
- **Hand-off:** spec-to-code
- **Before:** detail 3 says that only a failed removal or a killed run leaves a place, detail 7 names the take and exit 6 as the only exits that touch one, and step 6 of the take removes the own place after a take and not after a renewal
- **After:** the own place is removed at each ending of the wait that returns 0: after a take, after a renewal that follows a take whose answer was lost, and before a landing without a ticket. A renewal that read no place still pushes nothing more
- **Cause:** review finding
- **Reason:** a landing that waits no more left a live place, and the others waited behind it for up to a place's life with no line that said why
- **Evidence:** tools/push-main.sh#run_ticket_take; row 103 and the longer row 87 of tools/push-main.test.sh fail over the lander at 2f2e70435d and pass over this one (DERIVED from the builder's scratch run)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
