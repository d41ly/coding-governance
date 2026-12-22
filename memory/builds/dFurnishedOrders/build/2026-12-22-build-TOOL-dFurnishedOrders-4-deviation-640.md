# TOOL-dFurnishedOrders-4 deviation 640 — the render selftest's frame order gains the new block

**Serves:** deviation TOOL-dFurnishedOrders-4

- **Departs from:** `TOOL-dFurnishedOrders-4@rev-3` [scope]
- **Hand-off:** spec-to-code
- **Before:** Files touched names no render_agents.py beyond the renders it writes
- **After:** FRAME_ORDER lists the bug-classes block after the launch blocks, and the file joins the write set
- **Cause:** builder discovery
- **Reason:** Arm 25 compares every heading of a framed order with that tuple, so a block on every unit's order reds it
- **Evidence:** `tools/roles/render_agents.py#FRAME_ORDER`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-4
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
