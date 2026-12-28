# DEPL-dShippedRelease-137 deviation 1064 — a head cut off from its rows is malformed and not a report with no table

**Serves:** deviation DEPL-dShippedRelease-137

- **Departs from:** `DEPL-dShippedRelease-137@rev-4` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The spec names a break between two rows. A head alone reads no-appendix, whatever follows it.
- **After:** A head with a blank line under it and rows below that reads malformed, by the line of the first row.
- **Cause:** builder discovery
- **Reason:** The term count passes a CLEAN report that reads no-appendix, so every row of such a table was hidden. A head with nothing below it still reads no-appendix.
- **Evidence:** `tools/workflows/replay_scorer.py#read_appendix_table`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-137
- **Made-by:** lease-dShippedRelease
- **Origin:** written
