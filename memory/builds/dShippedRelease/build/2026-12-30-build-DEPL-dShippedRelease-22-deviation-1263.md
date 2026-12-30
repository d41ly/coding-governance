# DEPL-dShippedRelease-22 deviation 1263 — the policy read is the loop kit's

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-22@rev-9` [2 Scope, S3]
- **Hand-off:** spec-to-code
- **Before:** read_policy_value is the integrations kit's one policy read.
- **After:** It is imported from the loop kit's deploy_items.py, as the release program reads its own keys.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-15 brought no read of its own to this kit.
- **Evidence:** `tools/loop/deploy_items.py#read_policy_value`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
