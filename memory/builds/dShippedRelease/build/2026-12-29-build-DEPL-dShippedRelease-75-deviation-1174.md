# DEPL-dShippedRelease-75 deviation 1174 — the writer takes the receipt it adds to, and the row keeps its hooks

**Serves:** deviation DEPL-dShippedRelease-75

- **Departs from:** `DEPL-dShippedRelease-75@rev-4` [2 Scope S1]
- **Hand-off:** spec-to-code
- **Before:** write_retrust_order(target, hooks) appends kind, id, path, argv and state to the receipt's orders.
- **After:** write_retrust_order(target, hooks, receipt) adds the row to the receipt in hand and takes the place of write_retrust_row. A row for the same hooks gives way to it. The row holds hooks beside the five keys, and command is gone.
- **Cause:** builder discovery
- **Reason:** The update holds the receipt in memory and writes it at its end, so a write to the file would be lost. The owner's run reads the hooks to prove the row's id. argv says what command said, and two spellings of one command would drift.
- **Evidence:** `tools/govkit/codex_targets.py#write_retrust_order`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-75
- **Made-by:** lease-dShippedRelease
- **Origin:** written
