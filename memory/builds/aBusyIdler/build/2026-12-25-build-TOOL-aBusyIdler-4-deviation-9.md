# TOOL-aBusyIdler-4 deviation 9 — the walks differ on more shapes than one

**Serves:** deviation TOOL-aBusyIdler-4

- **Departs from:** `TOOL-aBusyIdler-4@rev-4` [4. Design, Where the two walks can differ; 9. Reuse audit, the two-answers line]
- **Hand-off:** spec-to-code
- **Before:** the two walks can still differ where a merge joins a line of history that lacks the path, and section 9 names that merge shape alone; the new walk starts at every add, so it meets the newest add HEAD meets
- **After:** the walks can differ wherever the path has more than one add, or where a merge joins a line that lacks it, and the date can then be earlier or later; the comment above the function says so and names three shapes seen to differ
- **Cause:** review finding
- **Reason:** item 5 of the closing review, round 1: a merge of two lines that both add the path, and a path removed and added again with commit dates out of order, each gave another date; the code stays and no arm pins those dates
- **Evidence:** `tools/unattended/lib-unattended.sh`
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of aBusyIdler under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aBusyIdler-4
- **Made-by:** owner
- **Origin:** written
