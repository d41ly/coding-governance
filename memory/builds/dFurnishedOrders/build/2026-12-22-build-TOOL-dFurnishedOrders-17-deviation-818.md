# TOOL-dFurnishedOrders-17 deviation 818 — the frame fixture's heading order gains the code block

**Serves:** deviation TOOL-dFurnishedOrders-17

- **Departs from:** `TOOL-dFurnishedOrders-17@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names no render_agents.py
- **After:** FRAME_ORDER in render_agents.py lists the code heading after the legacy one
- **Cause:** builder discovery
- **Reason:** The default every-role gives the framed builder order of that arm the slot, so its exact heading order moves
- **Evidence:** `tools/roles/render_agents.py#FRAME_ORDER`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-17
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
