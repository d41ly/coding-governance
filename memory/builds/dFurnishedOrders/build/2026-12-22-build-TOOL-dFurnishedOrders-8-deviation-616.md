# TOOL-dFurnishedOrders-8 deviation 616 — gov-builder keeps its check that a spec can be built as written

**Serves:** deviation TOOL-dFurnishedOrders-8

- **Departs from:** `TOOL-dFurnishedOrders-8@rev-4` [scope]
- **Hand-off:** spec-to-code
- **Before:** S8 deletes the builder's order to read the spec whole and names no other order in that file.
- **After:** the paragraph telling the builder to probe the spec's claims before its first product edit stands.
- **Cause:** builder discovery
- **Reason:** TOOL-aLightenedLoop-4 added it after the spec's base as the input of the deviation records, and deleting it would undo a later decision this spec never weighed.
- **Evidence:** `tools/roles/agents/gov-builder.agent.md`, the paragraph opening Before your first product edit; commit b962a53c3b
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-8
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
