# TOOL-aCountedHours-38 deviation 52 — a sibling's state is read at the pass commit, where that commit is on the run's own line

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the open siblings are derived at P, the first parent of the landing, and by an earlier deviation their spec statuses and defer rows are read in P's tree too
- **After:** the statuses and the run-state file are both read at the pass commit where it was made on the run's own line, and at P where the pass was merged from its own tree; the window ends and the side-by-side comparison stay at P
- **Cause:** review finding
- **Reason:** closing review round 3, H1: the commit check reads what the pass commit is about to record, so a defer row or a status staged into that commit released the path there, and check 23, reading its parent, counted the same write as held
- **Evidence:** tools/unattended/check-unattended.sh, resolve_landing_parent and scan_held_writes
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
