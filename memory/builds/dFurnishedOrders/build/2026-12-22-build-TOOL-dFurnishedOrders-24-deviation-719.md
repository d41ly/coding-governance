# TOOL-dFurnishedOrders-24 deviation 719 — the return check the criteria call is named check_return

**Serves:** deviation TOOL-dFurnishedOrders-24

- **Departs from:** `TOOL-dFurnishedOrders-24@rev-4` [acceptance]
- **Hand-off:** spec-to-code
- **Before:** Criterion 3 and scope item 4 call `roles_lib.validate_return`
- **After:** The criterion holds of `check_return`, and no `validate_return` is added
- **Cause:** builder discovery
- **Reason:** The checker unit 19 built on carries the other name, and a second name for it would be an alias nobody else calls
- **Evidence:** `tools/roles/roles_lib.py#check_return`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-24
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
