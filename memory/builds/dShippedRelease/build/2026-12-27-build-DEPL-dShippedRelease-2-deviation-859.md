# DEPL-dShippedRelease-2 deviation 859 — a distill field that claims rows is refused after the stand-in row goes too, while no reader is here

**Serves:** deviation DEPL-dShippedRelease-2

- **Departs from:** `DEPL-dShippedRelease-2@rev-4` [2, Scope]
- **Hand-off:** spec-to-code
- **Before:** S3 reds a value other than an unarmed one while the stand-in row holds, and says nothing of the day the row is gone.
- **After:** `check_distill_field` refuses it until the stand-in row is gone and `read_distill_join` is in the module. It also refuses an unarmed line that names another commit.
- **Cause:** builder discovery
- **Reason:** S5 holds that a gone row with no reader is still an empty join, so the read-back must not turn green on that day. The line carries the full SHA so that a copied one is seen.
- **Evidence:** `tools/loop/deploy_items.py#check_distill_field`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-2
- **Made-by:** lease-dShippedRelease
- **Origin:** written
