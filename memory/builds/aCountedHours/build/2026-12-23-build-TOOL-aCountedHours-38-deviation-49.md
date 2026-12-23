# TOOL-aCountedHours-38 deviation 49 — the pass's own dispatch row tells the run's line from the default branch

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the landing is the first commit on the first-parent line of HEAD that holds the pass commit, and deviation 37 steps past a prepared merge by the advertised tip and the dispatch anchor
- **After:** a first parent is on the run's own line where the run-state file in its tree holds this pass's dispatch row, and the walk steps past any other; the tip and the anchor are not read
- **Cause:** review finding
- **Reason:** closing review round 2, M1: with the advertised tip unread here and the anchor at the fork point, the default branch passed for the run's line, and a write the commit admitted was counted as held; every history the block tests passes with the row alone
- **Evidence:** tools/unattended/check-unattended.sh, resolve_landing_parent
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
