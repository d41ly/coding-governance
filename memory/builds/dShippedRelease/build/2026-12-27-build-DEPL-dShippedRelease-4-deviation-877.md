# DEPL-dShippedRelease-4 deviation 877 — a close that is over sends no notice

**Serves:** deviation DEPL-dShippedRelease-4

- **Departs from:** `DEPL-dShippedRelease-4@rev-8` [2, S5]
- **Hand-off:** spec-to-code
- **Before:** S5 posts each `landed` message that no mail ref of the build holds.
- **After:** `run_deploy_notify` posts nothing for a build whose lease reads terminal, and prints that the mailbox is closed.
- **Cause:** builder discovery
- **Reason:** After `deploy.unlease` the mail refs are gone, so a second walk found every notice missing and posted it again, which opened a mailbox that no lease is left to close.
- **Evidence:** `tools/loop/deploy_items.py#run_deploy_notify`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-4
- **Made-by:** lease-dShippedRelease
- **Origin:** written
