# TOOL-dFurnishedOrders-22 deviation 762 — the kit version line stays

**Serves:** deviation TOOL-dFurnishedOrders-22

- **Departs from:** `TOOL-dFurnishedOrders-22@rev-3` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The rollout moves `KIT_ROLES_VERSION` for the kit epoch leg
- **After:** The version line stays, so the kit epoch leg finding on the roles kit is the lander to clear
- **Cause:** builder discovery
- **Reason:** The build brief of the run gives every version line to the lander
- **Evidence:** `tools/roles/roles_lib.py#KIT_ROLES_VERSION`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-22
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
