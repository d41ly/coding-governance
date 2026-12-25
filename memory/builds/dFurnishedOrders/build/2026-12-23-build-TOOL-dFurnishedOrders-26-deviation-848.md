# TOOL-dFurnishedOrders-26 deviation 848 — the pass moves no kit version line

**Serves:** deviation TOOL-dFurnishedOrders-26

- **Departs from:** `TOOL-dFurnishedOrders-26@rev-4` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The rollout has KIT_ROLES_VERSION move for the kit epoch leg
- **After:** KIT_ROLES_VERSION stands as the pass found it, and the lander mints the move
- **Cause:** builder discovery
- **Reason:** The build brief of this unit leaves a kit version line to the lander and forbids a pass to bump one
- **Evidence:** `tools/roles/roles_lib.py#KIT_ROLES_VERSION`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-26
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
