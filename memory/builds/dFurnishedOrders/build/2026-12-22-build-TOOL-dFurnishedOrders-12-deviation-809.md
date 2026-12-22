# TOOL-dFurnishedOrders-12 deviation 809 — the slot adds no heading above an unfold

**Serves:** deviation TOOL-dFurnishedOrders-12

- **Departs from:** `TOOL-dFurnishedOrders-12@rev-5` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The drawing opens each unfold with a heading naming its namespace, while S4 hands the renderer's level 1 as printed and TOOL-dTotalRecall-14 S2 states no heading there
- **After:** The slot hands what the renderer prints and writes no heading of its own
- **Cause:** builder discovery
- **Reason:** AC5's stub prints that heading itself, so a second one would double it, and each level 1 line already opens with its tag
- **Evidence:** `tools/roles/roles_lib.py#render_map_slot`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-12
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
