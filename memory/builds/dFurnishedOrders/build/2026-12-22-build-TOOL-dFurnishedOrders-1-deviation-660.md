# TOOL-dFurnishedOrders-1 deviation 660 — the recall check reads records under the memory root alone, so its fixture cites one there

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [AC4]
- **Hand-off:** spec-to-code
- **Before:** The scratch row cites rec.md and the line names rec.md
- **After:** The fixture's record sits under the memory root and the line names it by that path
- **Cause:** builder discovery
- **Reason:** The scope hands the verb tracked paths under the memory root, and the fixture note puts the record there
- **Evidence:** `skills/session-kickoff/manifest-check.sh#check_card_recall`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
