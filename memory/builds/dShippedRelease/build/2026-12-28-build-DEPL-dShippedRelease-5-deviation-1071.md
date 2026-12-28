# DEPL-dShippedRelease-5 deviation 1071 — under close-only the owner is asked by the close and not by the item before the unlease

**Serves:** deviation DEPL-dShippedRelease-5

- **Departs from:** `DEPL-dShippedRelease-5@rev-6` [2 S5, S7]
- **Hand-off:** spec-to-code
- **Before:** S5 raises the item from the step that --deploy released runs, under both values of build.release-hold.
- **After:** Under close-only the item released declares its wait and raises nothing, and deploy.close, held on check_released, moves the hold on by the same function once the lease is over.
- **Cause:** builder discovery
- **Reason:** The walk goes from that item to deploy.unlease, which prunes the build's mail and the item with it, so the owner would be pushed a question that is gone a minute later.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_close`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-5
- **Made-by:** lease-dShippedRelease
- **Origin:** written
