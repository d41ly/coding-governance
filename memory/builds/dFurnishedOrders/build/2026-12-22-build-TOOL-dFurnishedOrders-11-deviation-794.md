# TOOL-dFurnishedOrders-11 deviation 794 — the ledger block has a second kit carrier, the gate-lint copy

**Serves:** deviation TOOL-dFurnishedOrders-11

- **Departs from:** `TOOL-dFurnishedOrders-11@rev-8` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the canonical ledger file and its memory-tree copy alone
- **After:** The grown block is carried byte-identical into the gate-lint copy too, which imports json for it and runs no verb of it
- **Cause:** builder discovery
- **Reason:** The parity table holds every carrier of the block, so a copy left out would drift
- **Evidence:** `tools/gate-lint/legacy_ledger.py#cmd_registrations`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-11
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
