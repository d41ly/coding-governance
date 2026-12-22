# TOOL-dFurnishedOrders-17 deviation 821 — the arm keeps the loop kit's own declaration verb

**Serves:** deviation TOOL-dFurnishedOrders-17

- **Departs from:** `TOOL-dFurnishedOrders-17@rev-5` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** The New arm line and AC2 stage a stub loop kit answering declaration and seed
- **After:** Arm 70 stubs the seed verb alone and lets the fixture's own loop kit answer declaration for item.build.unit-pass
- **Cause:** builder discovery
- **Reason:** The real verb already answers over the fixture with the role:gov-builder actor AC2 wants, so a second stub would check less
- **Evidence:** `tools/loop/loop_lib.py#run_declaration_command`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-17
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
