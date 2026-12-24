# TOOL-dFurnishedOrders-15 deviation 629 — the two probe stand-in rows S4 deletes are not in the loop table

**Serves:** deviation TOOL-dFurnishedOrders-15

- **Departs from:** `TOOL-dFurnishedOrders-15@rev-5` [scope]
- **Hand-off:** spec-to-code
- **Before:** S4 and the files-touched list delete the stand-in rows of item.probe.design and item.probe.judge-claimed from loop.toml.
- **After:** loop.toml is unchanged: it holds no such row, and the four tester items already name role:gov-tester as their actor.
- **Cause:** builder discovery
- **Reason:** TOOL-dPlacedRequest-7 landed its probe items with the actor in place and no stand-in row, so AC6 holds with no edit.
- **Evidence:** `tools/loop/loop.toml#item.probe.design`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-15
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
