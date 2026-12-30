# DEPL-dShippedRelease-138 deviation 1348 — the lock of a late close is the one that names its processes

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S25, S26 and S41, 6 AC14 and AC29, 4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** A lock under the stem late-landing holds a pid, an image and a start, check_late_close_lock_stale reads them, and the cases place a signal by a sentinel.
- **After:** Nothing is written. The lock beside the worktree records each process by its pid, its start token and its runtime, and is stale once every one is gone or its day is over. A pid that was given out again reads gone, and one nobody can read holds. A shell of its own takes the worktree away on any exit, so no case sends a signal. engine-late-close-held holds the second close.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-68, deviation 905, which DEPL-dShippedRelease-125 found standing. Two stale tests over one lock would be two answers.
- **Evidence:** `tools/unattended/lib-unattended.sh#check_dir_lock_stale`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
