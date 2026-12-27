# DEPL-aFittedClock-3 deviation 3 — the first read leaves out what an earlier uncommitted run of gov staged

**Serves:** deviation DEPL-aFittedClock-3

- **Departs from:** DEPL-aFittedClock-3@rev-2 [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** both verbs call the reader with the target alone, and every path dirty at the first call can refuse unless this run writes it.
- **After:** the first call also takes the receipt, and a path whose row records an oid leaves its answer where dirty_claimed_paths does not call that path dirty. An unstaged edit to a seed refuses every time. A staged one refuses once: the refused run records the index blob as the row's oid, so the next run reads it as gov's own staging. That content was in the index already, so no worktree-only work is folded in. A path with no worktree file, or with a name that is not ASCII, is never asked about and stays in the answer.
- **Cause:** review finding
- **Reason:** the first run stages a seed and the next one skips it, so the seed was dirty before that run and no write of it, and the second run refused over gov's own file.
- **Evidence:** the F2 cases of check_renormalize_guard, called directly, fail over a8f6d2ac1f for apply, apply --resume and update --write, and pass over this change.
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of DEPL-aFittedClock-3 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-aFittedClock-3
- **Made-by:** owner
- **Origin:** written
