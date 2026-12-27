# DEPL-dShippedRelease-60 deviation 935 — a value of the review field that no item writes is refused, and fires nothing

**Serves:** deviation DEPL-dShippedRelease-60

- **Departs from:** `DEPL-dShippedRelease-60@rev-4` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 names what the verb does with `disposed`, `not-placed` and `pending`, and says nothing of any other value.
- **After:** Any other value is exit 2, named, with no trigger and no write. An absent or refused record stays exit 1 and a dead probe exit 2. That is DEPL-dShippedRelease-80 S2 and S3.
- **Cause:** builder discovery
- **Reason:** Else a corrupt field would fire a review and be written over. The brief asks for the answer to be named.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_review`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-60
- **Made-by:** lease-dShippedRelease
- **Origin:** written
