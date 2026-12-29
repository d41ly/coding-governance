# DEPL-dShippedRelease-29 deviation 1190 — one function takes a tree and HEAD's, and each value of a patch is a line

**Serves:** deviation DEPL-dShippedRelease-29

- **Departs from:** `DEPL-dShippedRelease-29@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** derive_kit_report(rows, states, prior_tags, schemas) returns one row per line.
- **After:** derive_kit_report(now, prior) returns the printed lines, each argument the units and the kinds of one tree. A widening of a set prints one line a value, where the landed report joined them, and check_report_widenings compares those lines.
- **Cause:** builder discovery
- **Reason:** The report also needs gov's units, the repository's units, the overlay's rows and the held lines, which the four arguments do not hold. S4 keys its comparison on the value, so the line does too.
- **Evidence:** `tools/playbook/render_playbook.py#derive_kit_report`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-29
- **Made-by:** lease-dShippedRelease
- **Origin:** written
