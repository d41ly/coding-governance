# TOOL-dFurnishedOrders-31 deviation 751 — the version line stays

**Serves:** deviation TOOL-dFurnishedOrders-31

- **Departs from:** `TOOL-dFurnishedOrders-31@rev-3` [design]
- **Hand-off:** spec-to-code
- **Before:** The rollout moves `KIT_ROLES_VERSION` for the kit epoch leg
- **After:** The version line is untouched, and the kit epoch leg's finding on the roles kit is the lander's to clear
- **Cause:** builder discovery
- **Reason:** the build brief leaves a kit version line to the lander
- **Evidence:** `tools/roles/roles_lib.py#KIT_ROLES_VERSION`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-31
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
