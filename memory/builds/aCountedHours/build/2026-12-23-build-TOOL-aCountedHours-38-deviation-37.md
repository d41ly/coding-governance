# TOOL-aCountedHours-38 deviation 37 — the landing steps past a prepared merge onto the run's own line

**Serves:** deviation TOOL-aCountedHours-38

- **Departs from:** TOOL-aCountedHours-38@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the landing is the first commit on the first-parent line of HEAD that holds the pass commit, and P is its first parent
- **After:** where that parent is on the advertised tip while the pass is not, or lacks the dispatch anchor, the walk goes on from the parent that holds the pass, so P is on the run's own line
- **Cause:** review finding
- **Reason:** closing review B1: at the close HEAD is the merge push-main.sh --prepare made, every pass of the run then landed at that one commit, and a write the commit admitted was counted as held
- **Evidence:** tools/unattended/check-unattended.sh, resolve_landing_parent
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-38
- **Made-by:** lease-aCountedHours
- **Origin:** written
