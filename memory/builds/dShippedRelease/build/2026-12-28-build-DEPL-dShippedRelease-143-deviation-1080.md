# DEPL-dShippedRelease-143 deviation 1080 — a line under the head that holds no cell is no separator

**Serves:** deviation DEPL-dShippedRelease-143

- **Departs from:** `DEPL-dShippedRelease-143@rev-3` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 refuses the table unless every cell of table[1] matches the separator form.
- **After:** It is refused too where table[1] holds no cell at all, such as a bar alone or a row cut after its first cell.
- **Cause:** builder discovery
- **Reason:** A test of every cell passes over no cell, so such a line would be left out as the separator, and a row cut that short is a finding. No tracked review record holds one.
- **Evidence:** `tools/workflows/replay_scorer.py#read_appendix_table`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-143
- **Made-by:** lease-dShippedRelease
- **Origin:** written
