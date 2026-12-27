# DEPL-dShippedRelease-68 deviation 905 — the late worktree is made on its branch, under a lock, and its post-merge bar starts elsewhere

**Serves:** deviation DEPL-dShippedRelease-68

- **Departs from:** `DEPL-dShippedRelease-68@rev-5` [2, S2]
- **Hand-off:** spec-to-code
- **Before:** S2 makes a detached worktree, commits on a branch `records/<slug>`, and takes the worktree away.
- **After:** The worktree is added on that branch in one step, and the branch goes with it. A lock beside it holds a second close of the build on this node. A path there is taken away only where it is a worktree of this clone on that branch, or one of this clone whose git dir is gone, so its branch cannot be read, and any other path or a branch with no worktree is refused, exit 2. The lander starts no post-merge bar under the flag, and the driver asks for it with `--post-merge` from the session's tree where the landed tip declares `local`.
- **Cause:** builder discovery
- **Reason:** A killed run leaves its worktree and branch behind, and two closes of one build would remove each other's tree. A post-merge bar runs detached from the directory that is about to be removed.
- **Evidence:** `tools/unattended/unattended.sh#run_late_records_landing`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-68
- **Made-by:** lease-dShippedRelease
- **Origin:** written
