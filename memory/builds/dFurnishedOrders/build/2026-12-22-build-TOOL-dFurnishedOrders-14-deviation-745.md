# TOOL-dFurnishedOrders-14 deviation 745 — the unread-repairs note takes the renderer's note form

**Serves:** deviation TOOL-dFurnishedOrders-14

- **Departs from:** `TOOL-dFurnishedOrders-14@rev-6` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** the render prints a line opening `roles: note — repairs unread:`
- **After:** it prints `handoff: note — repairs unread: <why>`, as every note of `render` prints
- **Cause:** builder discovery
- **Reason:** the renderer has one note printer
- **Evidence:** `tools/roles/handoff.py#read_open_repairs`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-14
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
