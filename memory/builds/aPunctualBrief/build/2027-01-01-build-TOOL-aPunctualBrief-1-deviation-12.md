# TOOL-aPunctualBrief-1 deviation 12 — a sibling's pass commit does not end the misread walk

**Serves:** deviation TOOL-aPunctualBrief-1

- **Departs from:** `TOOL-aPunctualBrief-3@rev-3` [4]
- **Hand-off:** spec-to-code
- **Before:** the walk ends at a commit with the unit in its subject and not in its Pass: value, and a path outside the memory root
- **After:** it ends there only where that Pass: value is empty or holds none; a commit trailered for other units alone is passed over
- **Cause:** builder discovery
- **Reason:** finding M1 of the closing review's round 2: a sibling's pass that mentions the unit ended the walk, and the leg redded a unit whose own pass commit holds a usable row
- **Evidence:** tools/unattended/brief_row.py#scan_pass_commit
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-1
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
