# DEPL-dShippedRelease-85 deviation 975 — a report whose table does not read has no count, and is refused by what is wrong with it

**Serves:** deviation DEPL-dShippedRelease-85

- **Departs from:** `DEPL-dShippedRelease-85@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** derive_report_count counts the rows whose verdict cell reads confirmed, and a report with no such table counts 0. A table that is there and does not read has no stated answer.
- **After:** A head with no id or no verdict, a row not as long as the head, confirmed in another spelling, and a confirmed finding with no id of its own each raise, and the message says which. dispose-landing files nothing, exit 2, and the term reads forged · count.
- **Cause:** builder discovery
- **Reason:** A count of 0 over such a table would let a report with findings pass as one that found none, which is what the unit closes. The verb already refused all of them but the other spelling, which it read as no finding.
- **Evidence:** `tools/loop/deploy_items.py#parse_appendix_findings`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-85
- **Made-by:** lease-dShippedRelease
- **Origin:** written
