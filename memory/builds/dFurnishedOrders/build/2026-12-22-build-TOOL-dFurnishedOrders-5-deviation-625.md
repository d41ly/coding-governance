# TOOL-dFurnishedOrders-5 deviation 625 — the role factory and a loop fixture write the new required field

**Serves:** deviation TOOL-dFurnishedOrders-5

- **Departs from:** `TOOL-dFurnishedOrders-5@rev-5` [design]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names no path under tools/loop.
- **After:** tools/loop/factories.py writes verifies none into a new role, its fixture ceiling rises by the block's 329 bytes, and the fixture role rows of factories.py and loop_items.py carry the field.
- **Cause:** builder discovery
- **Reason:** S1 makes the field required, so a role the factory wrote without it would be an R2 defect the day it is written.
- **Evidence:** `tools/loop/factories.py#write_role`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-5
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
