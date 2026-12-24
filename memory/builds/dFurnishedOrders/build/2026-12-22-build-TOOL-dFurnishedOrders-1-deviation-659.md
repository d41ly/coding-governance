# TOOL-dFurnishedOrders-1 deviation 659 — an append that could not check counts its stale records as unknown

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [S4]
- **Hand-off:** spec-to-code
- **Before:** The appended line gains a count of stale records
- **After:** It prints a question mark for the count where the verb did not answer, and one unchecked line names the first record it could not measure and counts the rest
- **Cause:** builder discovery
- **Reason:** A zero there would read as verified, which the criterion for a missing kit forbids
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_card_recall`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
