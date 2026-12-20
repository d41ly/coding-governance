# TOOL-dEarlyVerdict-7 deviation 11 — the widen-measured plant reads its rows through a helper the spec's Inventory does not mint

**Serves:** deviation TOOL-dEarlyVerdict-7

- **Departs from:** `TOOL-dEarlyVerdict-7@rev-1` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the Inventory mints read_count_kind, measure_widened_rows, the three COUNT_ constants and the widen-measured plant, with render_table taking an optional extra field
- **After:** the plant also mints check_widened_rows, a py.function holding each widened row at its count, and write_cutoff_fixture takes the same optional count as render_table
- **Cause:** builder discovery
- **Reason:** four of the plant checks read a ledger row back by key, count and widened: disposition, and one helper beside check_plant_case serves all four where inline copies would not; the cutoff case reuses the cutoff fixture rather than copying it
- **Evidence:** tools/memory-tree/ratchet.py#check_widened_rows
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-7
- **Made-by:** lease-dEarlyVerdict
