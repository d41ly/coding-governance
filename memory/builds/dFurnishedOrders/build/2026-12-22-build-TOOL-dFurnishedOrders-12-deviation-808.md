# TOOL-dFurnishedOrders-12 deviation 808 — the map stands inside one handed fence

**Serves:** deviation TOOL-dFurnishedOrders-12

- **Departs from:** `TOOL-dFurnishedOrders-12@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The filled slot's drawing shows the map's lines as bare text of the work order
- **After:** Level 0 and every unfold stand in one fence, as the house index does
- **Cause:** builder discovery
- **Reason:** A heading or a backticked fact key printed by the renderer would otherwise be read as a block or an anchor of the order, and the anchor would refuse the render
- **Evidence:** `tools/roles/roles_lib.py#render_map_slot`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-12
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
