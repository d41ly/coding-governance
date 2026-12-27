# DEPL-dShippedRelease-15 deviation 923 — the node's own pass files are a third record kind

**Serves:** deviation DEPL-dShippedRelease-15

- **Departs from:** `DEPL-dShippedRelease-15@rev-8` [2, S15]
- **Hand-off:** spec-to-code
- **Before:** Two rows join the record kinds, release and release-exit.
- **After:** A third row, release-passes, declares the directory release under the git common dir, which holds the pick, verify and lock files of S6 and S9 and the slot's logs.
- **Cause:** builder discovery
- **Reason:** The pocket arm of the record kinds reds an entry of the common dir no row declares, and the first green core verdict on a node makes that directory.
- **Evidence:** `tools/memory-tree/record_kinds.py#check_pockets`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-15
- **Made-by:** lease-dShippedRelease
- **Origin:** written
