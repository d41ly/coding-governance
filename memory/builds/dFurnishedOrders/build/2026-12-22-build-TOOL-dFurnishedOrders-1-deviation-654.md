# TOOL-dFurnishedOrders-1 deviation 654 — the kit versions are left to the lander

**Serves:** deviation TOOL-dFurnishedOrders-1

- **Departs from:** `TOOL-dFurnishedOrders-1@rev-4` [rollout]
- **Hand-off:** spec-to-code
- **Before:** The rollout asks the three kits' version constants to move with their shipped bytes
- **After:** No version line moves in this pass
- **Cause:** builder discovery
- **Reason:** The brief leaves every version line to the lander, which mints them at the landing
- **Evidence:** `tools/codebase-map/map_lib.py#KIT_CODEBASE_MAP_VERSION`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-1
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
