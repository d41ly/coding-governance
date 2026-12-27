# DEPL-dShippedRelease-52 deviation 948 — a contained commit that no landing ended on has no derived tip

**Serves:** deviation DEPL-dShippedRelease-52

- **Departs from:** `DEPL-dShippedRelease-52@rev-5` [2, S2]
- **Hand-off:** spec-to-code
- **Before:** The no-record branch derives a tip for every commit the default branch contains.
- **After:** It derives one only for a commit on the default branch's first-parent line. Any other contained commit keeps its class, with the tip - and the reason.
- **Cause:** builder discovery
- **Reason:** A commit of a build's own branch is contained and is no landing, and its first-parent line leads down that branch, so whatever tip it reads is another landing's.
- **Evidence:** `tools/loop/deploy_items.py#read_landing_outcome`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-52
- **Made-by:** lease-dShippedRelease
- **Origin:** written
