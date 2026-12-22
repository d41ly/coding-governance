# TOOL-dFurnishedOrders-25 deviation 652 — the inline readers fork F2 cites by line have moved

**Serves:** deviation TOOL-dFurnishedOrders-25

- **Departs from:** `TOOL-dFurnishedOrders-25@rev-2` [open questions]
- **Hand-off:** spec-to-code
- **Before:** F2 cites two inline MEMORY_ROOT readers by line ranges of the policy kit's checker and of the runlog kit's shared module
- **After:** Both readers stand elsewhere in their files; the pick is unchanged and no reader is copied
- **Cause:** builder discovery
- **Reason:** Both files changed after the spec's base, so the cited ranges hold other code
- **Evidence:** `tools/runlog/runlog_lib.py#resolve_memory_root`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-25
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
