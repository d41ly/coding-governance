# TOOL-dFurnishedOrders-6 deviation 754 — the record lives under the gov folder of the git common dir

**Serves:** deviation TOOL-dFurnishedOrders-6

- **Departs from:** `TOOL-dFurnishedOrders-6@rev-5` [S6]
- **Hand-off:** spec-to-code
- **Before:** The record is `<git common dir>/answered-calls/<session_id>.jsonl`.
- **After:** The record is `<git common dir>/gov/answered-calls/<session_id>.jsonl`, homed by the row `record.answered-calls`.
- **Cause:** builder discovery
- **Reason:** A top-level common-dir entry no branch homes reds the record-kinds leg on every other branch's worktree, and `gov/` is homed on all of them.
- **Evidence:** `tools/memory-tree/record-kinds.toml#record.answered-calls`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-6
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
