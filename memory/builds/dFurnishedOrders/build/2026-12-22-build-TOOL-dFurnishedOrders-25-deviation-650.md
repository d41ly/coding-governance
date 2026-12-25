# TOOL-dFurnishedOrders-25 deviation 650 — the load precedent the spec cites by line has moved, and the step finds the kit through resolve_kit_dir

**Serves:** deviation TOOL-dFurnishedOrders-25

- **Departs from:** `TOOL-dFurnishedOrders-25@rev-2` [scope]
- **Hand-off:** spec-to-code
- **Before:** S4 has the parser loaded by file path as govkit loads check-arms.py, cited by a line, and names no way to find the memory-tree kit
- **After:** The step loads tree_lib.py by path as gov_tree_lib, from the directory upgrade_steps.resolve_kit_dir answers for gov's own memory-tree kit
- **Cause:** builder discovery
- **Reason:** The cited line has moved, and a file under tools/ may not spell another kit's path, which the sibling steps avoid through the same resolver
- **Evidence:** `tools/govkit/upgrade_steps.py#resolve_kit_dir`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-25
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
