# DEPL-dShippedRelease-26 deviation 1223 — the native half runs in a scratch clone and not in the worktree

**Serves:** deviation DEPL-dShippedRelease-26

- **Departs from:** `DEPL-dShippedRelease-26@rev-8` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** `--native` takes HEAD as the SHA and the worktree as the tree.
- **After:** `--native` takes HEAD and runs its half in a scratch `git clone --local` at it, as the Windows half does.
- **Cause:** builder discovery
- **Reason:** The runner files a full bar's verdict for the tree it ran, in the common git dir, and the reader of that slot grades no manifest. A partition's green in the worktree would read there as a whole bar's.
- **Evidence:** `tools/run-gates/verdict_backends.py#check_local_record`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-26
- **Made-by:** lease-dShippedRelease
- **Origin:** written
