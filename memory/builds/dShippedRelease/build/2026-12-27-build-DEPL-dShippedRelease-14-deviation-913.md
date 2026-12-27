# DEPL-dShippedRelease-14 deviation 913 — the walk runs the landing review's verb whether or not a row places one

**Serves:** deviation DEPL-dShippedRelease-14

- **Departs from:** `DEPL-dShippedRelease-14@rev-8` [2, S6]
- **Hand-off:** spec-to-code
- **Before:** Before the item a derive_breakpoints row's position names, run_deploy_items runs the row's verb.
- **After:** run_deploy_items runs --deploy review ahead of item.deploy.notify on every walk that reaches it, and reads no row itself. The breakpoint's name and its place are read from STAGE_REVIEWS, and its verb is the constant REVIEW_VERB of deploy_items.py.
- **Cause:** builder discovery
- **Reason:** S2 holds the close on pending, and the verb alone writes not-placed. Keyed on a row, a landing at the default review.deploy would keep pending and never close, against section 4's Rollout of one printed line and no review. DEPL-dShippedRelease-108 S1 asks for the same step.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_items`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-14
- **Made-by:** lease-dShippedRelease
- **Origin:** written
