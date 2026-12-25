# TOOL-dFurnishedOrders-22 deviation 764 — the check is a library function

**Serves:** deviation TOOL-dFurnishedOrders-22

- **Departs from:** `TOOL-dFurnishedOrders-22@rev-3` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** The check is a branch of `check_roles`, and the inventory mints no function
- **After:** The check is `check_role_subject` in the roles library, called from the R3 reads checks, as the check of `verifies` is
- **Cause:** builder discovery
- **Reason:** The sibling check already lives in the library, and a builder is refused the checker, so a function is what this pass can observe
- **Evidence:** `tools/roles/roles_lib.py#check_role_subject`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-22
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
