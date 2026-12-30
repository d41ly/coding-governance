# DEPL-dShippedRelease-22 deviation 1260 — the asks are read at the commit the mirror names

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-22@rev-9` [2 Scope, S2]
- **Hand-off:** spec-to-code
- **Before:** The reader runs gen_build_index.py --asks --all --json, which reads the working tree.
- **After:** It adds --at and the sha of HEAD, so the file holds the asks of the commit its sha names.
- **Cause:** builder discovery
- **Reason:** The working tree may hold an ask nobody committed, and two worktrees share the file. A sha beside another tree's asks would be false.
- **Evidence:** `tools/memory-tree/gen_build_index.py#read_backlog_at_rev`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
