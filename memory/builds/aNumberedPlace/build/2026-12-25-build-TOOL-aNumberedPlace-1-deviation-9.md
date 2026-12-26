# TOOL-aNumberedPlace-1 deviation 9 — exit 6 for a place that cannot be read has a hint of its own

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [4. Design / What the lines say]
- **Hand-off:** spec-to-code
- **Before:** exit 6 has two hints, the release of a ticket and `A place has no release verb; it expires`
- **After:** where only a place that did not come holds the ticket back, the hint is `Its object did not come from <remote>; a wait of 30 s or more goes on without it`. `help/landing.md` explains the waiting line, that exit 6 and the extra polls, and gives the same wait
- **Cause:** review finding
- **Reason:** the expiry of such a place changes nothing, since its object is not read, so the old hint named a remedy that does not work
- **Evidence:** tools/push-main.sh#run_ticket_take and help/landing.md; row 105 fails over the lander at 82a3ee0ca4, row 116 fails over the page at 82a3ee0ca4, and both pass over this commit (DERIVED from the builder's scratch run)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
