# TOOL-dFurnishedOrders-4 deviation 646 — a bug-class bullet with no backticked name refuses the render

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** S4 takes the names from the sub-head and says nothing of a bullet in another shape
- **After:** A bullet under the sub-head that opens with no backticked name exits 1 quoting it, as an unknown class does
- **Cause:** builder discovery
- **Reason:** Skipping it would render searched-empty for a spec that meant to name a class, the case AC4 refuses
- **Evidence:** `tools/roles/roles_lib.py#read_bug_class_names`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
