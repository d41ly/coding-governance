# TOOL-dFurnishedOrders-72 deviation 881 — three other callers of check_row_recorded compare the whole row, not four

**Serves:** deviation TOOL-dFurnishedOrders-72

- **Departs from:** `TOOL-dFurnishedOrders-72@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S1 says four other callers of check_row_recorded need the whole-row compare
- **After:** Three callers beside write_owner_hold keep the two-argument form: write_refusal and the park-item and park-build arms of verb_dispatch
- **Cause:** builder discovery
- **Reason:** The count in the spec holds the caller this unit changes, and no behaviour rests on it
- **Evidence:** `tools/unattended/unattended.sh#check_row_recorded`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-72
- **Made-by:** owner
- **Origin:** written
