# TOOL-dFurnishedOrders-31 deviation 750 — dropping the outcome condition raises, so the arm carries a second staged break

**Serves:** deviation TOOL-dFurnishedOrders-31

- **Departs from:** `TOOL-dFurnishedOrders-31@rev-3` [gates]
- **Hand-off:** spec-to-code
- **Before:** The new arm is staged by dropping S1's condition, so the field table takes a branch
- **After:** With the condition dropped the factory raises a KeyError and every case of arm 63 is unprinted; the suite also names a break that does add a branch, the shared member joined to `anyOf`, and the cases sit in arm 63, whose branches case reads a branch with no outcome without raising
- **Cause:** builder discovery
- **Reason:** the factory reads the outcome of every table it keeps, so its own check goes red before any branch is rendered
- **Evidence:** `tools/roles/roles_lib.py#derive_return_arms`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-31
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
