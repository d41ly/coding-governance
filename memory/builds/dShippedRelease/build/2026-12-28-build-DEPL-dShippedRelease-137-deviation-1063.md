# DEPL-dShippedRelease-137 deviation 1063 — a row below the table with one of its two edge bars gone is refused too

**Serves:** deviation DEPL-dShippedRelease-137

- **Departs from:** `DEPL-dShippedRelease-137@rev-4` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 refuses any line that opens on a bar after the table ended.
- **After:** A line that opens or closes on an unescaped bar is refused there. A bar inside a sentence is not.
- **Cause:** builder discovery
- **Reason:** A row that lost its leading bar ends the table, and as the last row it was dropped without a word. The class parser-drops-rows-it-cannot-place counts it as a row. No tracked review record holds a bar below its table.
- **Evidence:** `tools/workflows/replay_scorer.py#read_appendix_table`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-137
- **Made-by:** lease-dShippedRelease
- **Origin:** written
