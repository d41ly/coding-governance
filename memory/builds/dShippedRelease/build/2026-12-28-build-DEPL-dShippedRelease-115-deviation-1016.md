# DEPL-dShippedRelease-115 deviation 1016 — a malformed table is refused in its own words, and only a missing one prints no appendix

**Serves:** deviation DEPL-dShippedRelease-115

- **Departs from:** `DEPL-dShippedRelease-115@rev-5` [2]
- **Hand-off:** spec-to-code
- **Before:** S2 prints dispose, the sha and no appendix under the verdict on every failure of the rule, a malformed table of S4 among them.
- **After:** That line is printed for a report with no table. One whose table lacks a column keeps the refusal it had, exit 2, which names the column.
- **Cause:** builder discovery
- **Reason:** The report holds an appendix there, so the line would be false, and AC2 asks only for the exit. A reader needs the column's name to repair the table.
- **Evidence:** `tools/loop/deploy_items.py#check_report_table`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-115
- **Made-by:** lease-dShippedRelease
- **Origin:** written
