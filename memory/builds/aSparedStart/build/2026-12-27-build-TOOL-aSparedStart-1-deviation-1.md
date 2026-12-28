# TOOL-aSparedStart-1 deviation 1 — the symbol map gains one row, for a helper of the new test arm

**Serves:** deviation TOOL-aSparedStart-1

- **Departs from:** `TOOL-aSparedStart-1@rev-1` [Inventory]
- **Hand-off:** spec-to-code
- **Before:** no new function is minted, so the symbol map does not move
- **After:** the arm in dispatch.test.sh has a helper, run_need, and the pre-commit render adds its row to memory/map/generated/symbols.json; no product function is minted
- **Cause:** builder discovery
- **Reason:** the arm runs the same pack seven times and reads its mark after each run, so the mark is cleared and read in one place; the map indexes shell functions of a suite too
- **Evidence:** `tools/runtime/dispatch.test.sh#run_need`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aSparedStart under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSparedStart-1
- **Made-by:** lease-aSparedStart
- **Origin:** written
