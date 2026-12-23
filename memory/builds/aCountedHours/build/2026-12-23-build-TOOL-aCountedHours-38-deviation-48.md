# TOOL-aCountedHours-38 deviation 48 — a sibling deferred at the landing holds nothing at the close

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** an open sibling is one whose window end is not in the history of P, less one whose spec reads CLOSED or WONTDO there, by an earlier deviation
- **After:** a sibling whose spec reads DEFERRED in P's tree, and whose last row in the run-state file at P is a defer row, is not open either; a run-state file git cannot read there counts the write as held
- **Cause:** review finding
- **Reason:** closing review round 2, H1: the commit check drops a deferred unit too, so a write it admitted was held at the close once that unit was dispatched again
- **Evidence:** tools/unattended/check-unattended.sh, read_unit_statuses and scan_held_writes
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
