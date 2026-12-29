# DEPL-dShippedRelease-76 deviation 1154 — the canary asks under each process the update starts, the ones that drop git's variables among them

**Serves:** deviation DEPL-dShippedRelease-76

- **Departs from:** `DEPL-dShippedRelease-76@rev-3` [2 Scope S3]
- **Hand-off:** spec-to-code
- **Before:** canary-fill runs git credential fill under derive_update_env's result alone, and two-envs is a case of its own.
- **After:** canary-fill asks under a plain environment, the clone's, the update's, and the update's with the grant's helper added, an operator's own helper configured each time. two-envs is a name of secret-path, whose update now runs from an engine that logs the environment of each process it starts, and git is asked under each distinct one.
- **Cause:** builder discovery
- **Reason:** A child that drops every GIT_ name reads the node's own system configuration again, which the update's own environment does not show, and secret-path already made the offer AC1 describes.
- **Evidence:** `tools/govkit/offer.py#check_children`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-76
- **Made-by:** lease-dShippedRelease
- **Origin:** written
