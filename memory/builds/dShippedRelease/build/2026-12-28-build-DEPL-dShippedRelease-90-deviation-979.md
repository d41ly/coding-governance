# DEPL-dShippedRelease-90 deviation 979 — the disposal writes no range into the report, and refuses one that states none

**Serves:** deviation DEPL-dShippedRelease-90

- **Departs from:** `DEPL-dShippedRelease-90@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** dispose-landing writes a Reviewed range line under the report's Serves line, refuses a report that already holds another, and leaves the bytes as they are on a second run, the second half of AC2.
- **After:** dispose-landing writes no byte into the report. A report whose opening states another range, none, or a second one is refused, exit 2, before a finding is filed, and review keeps its value. An unstamped report is therefore refused where AC2 has it written.
- **Cause:** builder discovery
- **Reason:** The brief rules it, item 10: DEPL-dShippedRelease-110 S1 states that this stamp is not built, since a line the disposal writes binds any report to any landing and the term would then read the disposal's own word.
- **Evidence:** `tools/loop/deploy_items.py#run_review_disposal`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-90
- **Made-by:** lease-dShippedRelease
- **Origin:** written
