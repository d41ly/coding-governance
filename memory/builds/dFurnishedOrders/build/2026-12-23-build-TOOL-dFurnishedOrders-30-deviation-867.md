# TOOL-dFurnishedOrders-30 deviation 867 — the pass raised the assertion floor its New arm line leaves at none

**Serves:** deviation TOOL-dFurnishedOrders-30

- **Departs from:** `TOOL-dFurnishedOrders-30@rev-6` [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** Each New arm line gives none as the floor to move
- **After:** The floors went from 1146 to 1155 in tools/workflows/unattended-build.test.sh, from 647 to 653 in tools/workflows/tier2-review.test.sh, from 31 to 34 in tools/unattended/adopt-unattended.test.sh and from 529 to 533 in skills/session-kickoff/manifest-check.test.sh
- **Cause:** builder discovery
- **Reason:** The pass added assertions to the suite and raised the floor with them, so an arm that stops running is counted
- **Evidence:** commit 7403c14b23, the FLOOR_ASSERTIONS lines of its diff
- **Risk:** additive
- **Approver:** author, the main loop of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-30
- **Made-by:** owner
- **Origin:** written
