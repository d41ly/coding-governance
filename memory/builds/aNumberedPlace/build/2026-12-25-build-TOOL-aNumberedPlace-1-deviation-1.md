# TOOL-aNumberedPlace-1 deviation 1 — a refused removal of a dead place does not count against the landing's own place

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [4. Design / The take]
- **Hand-off:** spec-to-code
- **Before:** each refused place write counts, the removal of a long-dead place too, and after the third in a row the call prints `no place kept` and writes no more places
- **After:** a refused removal of a dead place is not counted and prints nothing, and the call tries no other removal; creations and renewals of the own place go on
- **Cause:** builder discovery
- **Reason:** on a remote that refuses deletions, three refused removals would end the renewals of a place the landing still has, so its number would expire in a long wait and a later landing would pass it, and the line would say that no place was kept when one was
- **Evidence:** tools/push-main.sh#run_ticket_take; a scratch remote whose update hook refuses each deletion, with place 1 long dead and a wait of 45 s, saw one refused deletion, no `no place kept` line, and exit 6 keeping place 2 (DERIVED from the builder's probe)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** owner
- **Origin:** written
