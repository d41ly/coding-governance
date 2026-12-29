# DEPL-dShippedRelease-29 deviation 1189 — the index is checked out in a scratch repository of its own, not in a worktree of the adopter's

**Serves:** deviation DEPL-dShippedRelease-29

- **Departs from:** `DEPL-dShippedRelease-29@rev-4` [2 S9]
- **Hand-off:** spec-to-code
- **Before:** The index is written as a commit with git write-tree and git commit-tree in the adopter's repository, and checked out in a detached scratch worktree that a finally clears away.
- **After:** The scratch is a repository of its own that reads the adopter's objects through an alternates file. It holds the tree, the commit and a copy of the index, and has on disk only what a composition reads.
- **Cause:** builder discovery
- **Reason:** The brief asks that a run killed inside leaves no worktree entry, no ref and no index change, and that no hook and no filter runs. A finally does not run in a killed process, and git worktree add runs the post-checkout hook. A checkout of a whole product tree would also cost more than the render.
- **Evidence:** `tools/playbook/render_playbook.py#write_index_worktree`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-29
- **Made-by:** lease-dShippedRelease
- **Origin:** written
