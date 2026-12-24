# TOOL-dFurnishedOrders-29 deviation 851 — excluding gov-planner alone is refused by the loop kit's row checks

**Serves:** deviation TOOL-dFurnishedOrders-29

- **Departs from:** `TOOL-dFurnishedOrders-29@rev-11` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC18 has a render succeed once instructions.exclude names gov-planner
- **After:** The render succeeds with its one note where no loop row acts as the excluded role, and with the shipped rows the item matrix refuses first, naming the rows to move
- **Cause:** builder discovery
- **Reason:** The shipped loop rows seat gov-planner as an actor, and the loop kit's own exclude check refuses an exclusion a row still names, which this unit does not own
- **Evidence:** `tools/roles/roles_lib.py#read_item_matrix`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-29
- **Made-by:** owner
- **Origin:** written
