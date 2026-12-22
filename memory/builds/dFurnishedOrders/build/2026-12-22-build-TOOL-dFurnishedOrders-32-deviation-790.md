# TOOL-dFurnishedOrders-32 deviation 790 — the kit version line is left to the lander

**Serves:** deviation TOOL-dFurnishedOrders-32

- **Departs from:** `TOOL-dFurnishedOrders-32@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The rollout moves `KIT_ROLES_VERSION` for the kit epoch leg
- **After:** The version line stays, so the kit epoch leg finding on the roles kit is the lander to clear
- **Cause:** builder discovery
- **Reason:** The build brief of the run gives every version line to the lander
- **Evidence:** `tools/roles/roles_lib.py#KIT_ROLES_VERSION`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-32
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
