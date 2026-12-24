# TOOL-dFurnishedOrders-32 deviation 791 — the R3 entry check is extended where unit 22 built it

**Serves:** deviation TOOL-dFurnishedOrders-32

- **Departs from:** `TOOL-dFurnishedOrders-32@rev-5` [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** The entry check of R3 is placed in `tools/roles/check_roles.py`, and the two seams are cited by line range
- **After:** The group is checked in `check_role_subject` of the roles library, which R3 calls, and both seams were reached by symbol
- **Cause:** builder discovery
- **Reason:** TOOL-dFurnishedOrders-22 built the check in the library, and earlier units moved the cited lines
- **Evidence:** `tools/roles/roles_lib.py#check_role_subject`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-32
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
