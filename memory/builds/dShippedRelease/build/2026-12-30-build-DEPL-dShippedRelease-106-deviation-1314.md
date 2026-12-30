# DEPL-dShippedRelease-106 deviation 1314 — the order to trust a hook again keeps the command gov writes

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S40, S41, S57, S64, 6 AC21]
- **Hand-off:** spec-to-code
- **Before:** The row is keyed by each path and its new sha256, holds a `recipe` and no `argv`, and `attend` refuses an `argv`.
- **After:** SUPERSEDED by DEPL-dShippedRelease-75, deviations 1174 to 1176: the row is keyed by its hooks, a second move of them replaces it, and `attend` runs a command only where it is the one gov writes. Nothing was written here.
- **Cause:** builder discovery
- **Reason:** That unit decided after the finding, and a tracked receipt still names no command that `attend` would take.
- **Evidence:** `tools/govkit/codex_targets.py#write_retrust_order`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
