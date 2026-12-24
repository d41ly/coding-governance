# TOOL-dFurnishedOrders-23 deviation 776 — the cited loader line has moved

**Serves:** deviation TOOL-dFurnishedOrders-23

- **Departs from:** `TOOL-dFurnishedOrders-23@rev-3` [10. Reuse audit]
- **Hand-off:** spec-to-code
- **Before:** The index loader is cited by its line at the base of the spec
- **After:** The same loader is reached by symbol, `loadRoleIndex`
- **Cause:** builder discovery
- **Reason:** Earlier units moved the line, and the symbol still holds the seam
- **Evidence:** `tools/hooks/scratch-guard.js#loadRoleIndex`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-23
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
