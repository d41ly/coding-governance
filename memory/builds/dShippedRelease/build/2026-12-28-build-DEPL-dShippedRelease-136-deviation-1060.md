# DEPL-dShippedRelease-136 deviation 1060 — the parser the evidence names is the filter over the one that reads the table

**Serves:** deviation DEPL-dShippedRelease-136

- **Departs from:** `DEPL-dShippedRelease-136@rev-4` [1, 4 Evidence]
- **Hand-off:** spec-to-code
- **Before:** The goal and the evidence say that parse_appendix_rows tests the table for fewer than two lines and answers no-appendix.
- **After:** The test is in read_appendix_table, which the facts call prints from and parse_appendix_rows filters. The claim holds of it: a head and a separator is a table that reads with no row.
- **Cause:** builder discovery
- **Reason:** The read was split out by DEPL-dShippedRelease-116, and the spec kept the older name.
- **Evidence:** `tools/workflows/replay_scorer.py#read_appendix_table`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-136
- **Made-by:** lease-dShippedRelease
- **Origin:** written
