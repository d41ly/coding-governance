# DEPL-dShippedRelease-71 deviation 843 — a refused build leaves with every tree it queued, one exit row each

**Serves:** deviation DEPL-dShippedRelease-71

- **Departs from:** `DEPL-dShippedRelease-71@rev-3` [2, Scope S2]
- **Hand-off:** spec-to-code
- **Before:** `run_deploy_land` writes an exit row on `refused`, one for the tree refused.
- **After:** It writes one row for each tree of the build still standing, and the owner answer does the same. A row still matches one slug and tree.
- **Cause:** builder discovery
- **Reason:** A build prepared again on a moved branch queues a second tree while its first entry keeps its place, so an exit for the refused tree alone leaves the older entry at the head.
- **Evidence:** `tools/loop/deploy_items.py#write_build_exits`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-71
- **Made-by:** lease-dShippedRelease
- **Origin:** written
