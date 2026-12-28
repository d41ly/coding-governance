# DEPL-dShippedRelease-85 deviation 976 — the one read of the table answers the ids, and the count is their number

**Serves:** deviation DEPL-dShippedRelease-85

- **Departs from:** `DEPL-dShippedRelease-85@rev-4` [4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** The inventory mints derive_report_count alone, and Unit 14 S4 files from a reader of its own.
- **After:** parse_appendix_findings is the one read of the table and answers the ids. derive_report_count is their number, asked by the verb and by the term, and parse_confirmed_findings gives the verb the same ids once the verdict is tested.
- **Cause:** builder discovery
- **Reason:** The verb files by id, which a count does not give, and a count that parsed for itself would be a second read of one table.
- **Evidence:** `tools/loop/deploy_items.py#derive_report_count`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-85
- **Made-by:** lease-dShippedRelease
- **Origin:** written
