# TOOL-dFurnishedOrders-7 deviation 736 — the arm's bound names an outcome no role template admits

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§2 S3]
- **Hand-off:** spec-to-code
- **Before:** a role whose correction would change its task returns `diverged`
- **After:** the bound is rendered as the spec words it, and no role's outcome set holds `diverged`, so a role returning that word as its outcome fails the return check
- **Cause:** builder discovery
- **Reason:** AC3 pins the words, and widening each role's outcome set is no part of this unit
- **Evidence:** `tools/roles/role-schema.toml#return.repair`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
