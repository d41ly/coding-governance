# TOOL-aNumberedPlace-1 deviation 2 — row 99 is staged by a TERM trap that removes the place, since no exit trap runs on that TERM

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the staged break of row 99 is the place removed by the exit trap
- **After:** row 99 has two staged breaks, the signal defaults taken out of the wait, and a TERM trap that removes the place and exits
- **Cause:** builder discovery
- **Reason:** the lander traps TERM before it sets its EXIT trap, so once the wait restores the default a TERM ends bash with no EXIT trap run, and a removal staged there never runs: the row stayed green over it
- **Evidence:** tools/push-main.sh#run_ticket_take; over a copy of the lander whose EXIT trap removes the place the row passed and the trap printed nothing, and over each of the two breaks named here it failed (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** owner
- **Origin:** written
