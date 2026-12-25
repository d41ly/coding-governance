# TOOL-dFurnishedOrders-10 deviation 786 — the ledger file rule is one function, and the helpers the inventory leaves out

**Serves:** deviation TOOL-dFurnishedOrders-10

- **Departs from:** `TOOL-dFurnishedOrders-10@rev-6` [2. Scope S5, 4. Inventory]
- **Hand-off:** spec-to-code
- **Before:** write_role_metrics stands beside write_agent_ledger on its rules; the inventory names three functions of `handoff.py` and a flat METRIC_CLASSES
- **After:** the one-file-per-build rule is lifted out of write_agent_ledger into resolve_build_ledger, which both writers call; derive_metric_rows, check_metric_items, METRIC_FIELDS and `extract.read_transcript_orientation` are minted too, and METRIC_CLASSES maps each source to its closed classes
- **Cause:** builder discovery
- **Reason:** a second instance takes the shared rule, never a copy, and a class table keyed by source is what writes the rows of a source together
- **Evidence:** `tools/roles/handoff.py#resolve_build_ledger`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-10
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
