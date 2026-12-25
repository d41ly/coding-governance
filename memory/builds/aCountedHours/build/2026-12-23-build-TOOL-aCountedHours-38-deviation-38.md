# TOOL-aCountedHours-38 deviation 38 — a sibling whose spec reads CLOSED or WONTDO at the landing holds nothing at the close

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** an open sibling is one whose window end is not in the history of P
- **After:** a sibling whose unit's spec reads CLOSED or WONTDO in P's tree is not open either, whether or not it has a pass commit
- **Cause:** review finding
- **Reason:** closing review H3: the commit check drops a pass by that status, so a unit closed and dispatched again, or closed before its pass commit, was free at the commit and held at the close
- **Evidence:** tools/unattended/check-unattended.sh, read_closed_units
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
