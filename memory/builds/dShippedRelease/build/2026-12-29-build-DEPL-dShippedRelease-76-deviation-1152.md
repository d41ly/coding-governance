# DEPL-dShippedRelease-76 deviation 1152 — the two environments keep the names and the shape they landed with

**Serves:** deviation DEPL-dShippedRelease-76

- **Departs from:** `DEPL-dShippedRelease-76@rev-3` [2 Scope S1 S2]
- **Hand-off:** spec-to-code
- **Before:** derive_offer_git_env takes the scratch folder and the key and is new, and derive_update_env is build_step_env alone with GOVKIT_NO_REMOTE_PROBE=1.
- **After:** DEPL-dShippedRelease-16 landed both. derive_offer_git_env takes the root, the register's row and the scratch folder, and builds the helper through adopter_reading.build_grant_env, the one the reading of the adopters uses. Both also carry CLONE_CONFIG, three git settings that name no program and no credential.
- **Cause:** builder discovery
- **Reason:** The helper needs the policy's secret home and the host of the row's address, which a key alone does not give, and a second spelling of it would drift.
- **Evidence:** `tools/govkit/offer.py#derive_offer_git_env`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-76
- **Made-by:** lease-dShippedRelease
- **Origin:** written
