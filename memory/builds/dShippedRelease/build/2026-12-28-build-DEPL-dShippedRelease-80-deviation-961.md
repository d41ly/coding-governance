# DEPL-dShippedRelease-80 deviation 961 — the arms of S1 to S3 stood already, so deploy_items.py is not edited

**Serves:** deviation DEPL-dShippedRelease-80

- **Departs from:** `DEPL-dShippedRelease-80@rev-6` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names `tools/loop/deploy_items.py` for S1, S2 and S3.
- **After:** That file is unchanged. The pass adds the first walk of S4, a reading for each criterion under its case name, and one of a `review.breakpoints` member read from a landed commit.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-60 built the arms in the order of section 4, and recorded it in its deviations 934 and 935. Every reading of this pass held over that code as it stood.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_review`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-80
- **Made-by:** lease-dShippedRelease
- **Origin:** written
