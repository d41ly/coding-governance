# TOOL-aNumberedPlace-1 deviation 5 — a place that cannot be fetched holds the turn open for three sleeping polls

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [4. Design / The take]
- **Hand-off:** spec-to-code
- **Before:** step 4 goes on when the same listing fails twice, and the place that did not come counts for nobody
- **After:** for up to `PLACE_TRIES` sleeping polls no free ticket is taken and no own place is created, and a failed read in that time is one more poll. A wait that ends first is exit 6. After the polls one line names the place, `place <n> could not be read; going on without it`, and the place counts for nobody. The numbers that did not come are in a new global, `PLACE_LOST`
- **Cause:** review finding
- **Reason:** two failed fetches let a later landing take the ticket past the one that waited first, in silence, or gave one landing two places. With a wait of 0 exit 6 comes each time while the place cannot be fetched
- **Evidence:** tools/push-main.sh#run_ticket_take and tools/push-main.sh#read_landing_places; rows 105 and 106 of tools/push-main.test.sh fail over the lander at 2f2e70435d and pass over this one (DERIVED from the builder's scratch run)
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
