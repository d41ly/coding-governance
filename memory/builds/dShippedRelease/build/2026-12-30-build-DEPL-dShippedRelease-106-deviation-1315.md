# DEPL-dShippedRelease-106 deviation 1315 — a late landing takes away only a leftover that is plainly its own

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S46, S47, 6 AC25]
- **Hand-off:** spec-to-code
- **Before:** It opens with a forced removal and a prune, and makes its branch with `-B`.
- **After:** SUPERSEDED by DEPL-dShippedRelease-68, deviation 905: a path is taken away where it is a worktree of this clone on that branch, or one whose git dir is gone, under a lock, and any other is refused. Nothing was written here.
- **Cause:** builder discovery
- **Reason:** A forced removal could take another close's tree.
- **Evidence:** `tools/unattended/unattended.sh#check_wake_leftover`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
