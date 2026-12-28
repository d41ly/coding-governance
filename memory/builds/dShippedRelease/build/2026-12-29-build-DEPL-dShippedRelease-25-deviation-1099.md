# DEPL-dShippedRelease-25 deviation 1099 — the upgrade walk lifts release-0 to schema 4 before it reads this step alone

**Serves:** deviation DEPL-dShippedRelease-25

- **Departs from:** `DEPL-dShippedRelease-25@rev-7` [4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** tools/govkit/upgrade_walk.py is unchanged.
- **After:** check_step_isolation runs the up of govkit/receipt-schema-4 over the copy it hands to govkit/receipt-schema-5.
- **Cause:** builder discovery
- **Reason:** Release-0's receipt is at schema 3 and this step's up refuses it, so the isolation case would read needs-target for a step that needs none.
- **Evidence:** `tools/govkit/upgrade_walk.py#check_step_isolation`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-25
- **Made-by:** lease-dShippedRelease
- **Origin:** written
