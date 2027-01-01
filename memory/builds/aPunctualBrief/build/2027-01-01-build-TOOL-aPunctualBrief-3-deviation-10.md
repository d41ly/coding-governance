# TOOL-aPunctualBrief-3 deviation 10 — the misread rule gives a unit up at an untrailered build

**Serves:** deviation TOOL-aPunctualBrief-3

- **Departs from:** `TOOL-aPunctualBrief-3@rev-2` [4]
- **Hand-off:** spec-to-code
- **Before:** the rule takes the earliest later commit with one parent, the unit in its Pass: value and a path outside the build's folder
- **After:** the walk ends with no such commit, and the unit stands, at a one-parent commit that names the unit in its subject, lacks it in Pass: and wrote outside the memory root
- **Cause:** builder discovery
- **Reason:** finding H1 of the closing review: a row stamped after the real build settled its unit at a later trailered fix
- **Evidence:** tools/unattended/brief_row.py#scan_pass_commit
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-3
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
