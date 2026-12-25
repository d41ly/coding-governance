# TOOL-aNumberedPlace-1 deviation 8 — a place that cannot be read and is numbered behind the own live place holds nothing back

**Serves:** deviation TOOL-aNumberedPlace-1

- **Departs from:** TOOL-aNumberedPlace-1@rev-1 [4. Design / The take]
- **Hand-off:** spec-to-code
- **Before:** step 4 of the take, as deviation 5 changed it, leaves the turn open for each place whose object did not come, whatever its number
- **After:** once the own live place is known, `read_landing_places` drops each higher number from `PLACE_LOST`, so such a place holds back neither the ticket nor a poll. A lower number still holds the turn, and `PLACE_NEXT` still counts each number listed
- **Cause:** review finding
- **Reason:** the first landing in line was held back by a later one: with a wait of 0 it ended in exit 6 beside a free ticket
- **Evidence:** tools/push-main.sh#read_landing_places; row 112 of tools/push-main.test.sh fails over the lander at 82a3ee0ca4 and passes over this one (DERIVED from the builder's scratch run)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aNumberedPlace under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNumberedPlace-1
- **Made-by:** lease-aNumberedPlace
- **Origin:** written
