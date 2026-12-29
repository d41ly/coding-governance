# DEPL-dShippedRelease-16 deviation 1143 — two environments, and the update gets the one with no helper

**Serves:** deviation DEPL-dShippedRelease-16

- **Departs from:** `DEPL-dShippedRelease-16@rev-4` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** S4 spawns the update with the same environment as the clone, the grant's helper included, while S1 refuses a helper that is not empty and S8 says that the update never holds the grant.
- **After:** The clone, the probe and the push run under derive_offer_git_env, which holds the helper, and the update under derive_update_env, which does not.
- **Cause:** builder discovery
- **Reason:** S1 and S8 cannot hold beside S4 as written, and DEPL-dShippedRelease-76 states the same split.
- **Evidence:** `tools/govkit/offer.py#derive_update_env`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-16
- **Made-by:** lease-dShippedRelease
- **Origin:** written
