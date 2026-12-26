# TOOL-aNumberedPlace-1 deviation 12 — the hint of exit 6 for a place that did not come names that place

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [4. Design / What the lines say]
- **Hand-off:** spec-to-code
- **Before:** exit 6 has two hints, and deviation 9 adds a third that starts with `Its object did not come from <remote>`
- **After:** the third hint is `The object of place <n> did not come from <remote>; a wait of 30 s or more goes on without it`, with each such number joined by `and`
- **Cause:** review finding
- **Reason:** after `Run by <utc>, it keeps place <N>.` the words `Its object` read as the place this landing keeps
- **Evidence:** tools/push-main.sh#run_ticket_take; row 105 of tools/push-main.test.sh fails over the lander at 7efb7930c6 and passes over this commit (DERIVED from the builder's scratch run)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
