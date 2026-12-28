# DEPL-dShippedRelease-108 deviation 985 — the step of S1 to S3 stood already, so deploy_items.py is not edited

**Serves:** deviation DEPL-dShippedRelease-108

- **Departs from:** `DEPL-dShippedRelease-108@rev-4` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names `tools/loop/deploy_items.py` for S1 and S2.
- **After:** That file is unchanged, and so is every other product file. The pass changes the fixture alone, which now walks the step.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-14 built the step in its own pass: the walk runs the review verb ahead of the item where `STAGE_REVIEWS` places it, whatever the policy says. Every reading of this pass held over that code as it stood.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_items`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-108
- **Made-by:** lease-dShippedRelease
- **Origin:** written
