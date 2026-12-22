# TOOL-dFurnishedOrders-9 deviation 777 — an actor the catalogue does not hold reads pending and is not refused

**Serves:** deviation TOOL-dFurnishedOrders-9

- **Departs from:** `TOOL-dFurnishedOrders-9@rev-5` [6. Acceptance criteria AC3]
- **Hand-off:** spec-to-code
- **Before:** Arm 1 refuses the ghost actor, naming gov-ghost
- **After:** The ghost-actor plant holds the declaration check to one pending line naming gov-ghost and no refusal, beside the matrix listing the item undeclared
- **Cause:** builder discovery
- **Reason:** The landed declaration check prints pending for a role the catalogue lacks, and changing that verdict is another unit's work; the run picked this reading
- **Evidence:** `tools/loop/loop_lib.py#check_item_declarations`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-9
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
