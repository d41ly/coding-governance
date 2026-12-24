# TOOL-dFurnishedOrders-8 deviation 619 — an unresolved slice exits the renderer with 2, not 1

**Serves:** deviation TOOL-dFurnishedOrders-8

- **Departs from:** `TOOL-dFurnishedOrders-8@rev-4` [design]
- **Hand-off:** spec-to-code
- **Before:** the render refuses an unresolved slice with exit 1.
- **After:** render_agents.py exits 2, and check_roles.py exits 1 as AC3 asks.
- **Cause:** builder discovery
- **Reason:** 2 is the exit the renderer already gives every catalogue it cannot read, and 1 is its stale-render answer, which a caller must tell apart.
- **Evidence:** `tools/roles/render_agents.py#run_mode`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-8
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
