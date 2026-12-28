# DEPL-dShippedRelease-116 deviation 989 — the facts line also says what is wrong with a table

**Serves:** deviation DEPL-dShippedRelease-116

- **Departs from:** `DEPL-dShippedRelease-116@rev-6` [2 Scope S2]
- **Hand-off:** spec-to-code
- **Before:** S2 has `--facts` print one JSON line holding `table` and `rows`.
- **After:** The line holds a third key, `why`: empty beside `ok`, else the parser's own words for the table it could not read.
- **Cause:** builder discovery
- **Reason:** `dispose-landing` already told a person which column or row is wrong, and its help page says that it does. Two keys alone would have lost that.
- **Evidence:** `tools/workflows/review_replay.py#print_report_facts`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-116
- **Made-by:** lease-dShippedRelease
- **Origin:** written
