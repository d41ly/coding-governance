# DEPL-dShippedRelease-21 deviation 797 — the inline row runs at stage 0

**Serves:** deviation DEPL-dShippedRelease-21

- **Departs from:** `DEPL-dShippedRelease-21@rev-5` [S8]
- **Hand-off:** spec-to-code
- **Before:** lib's `[[generated]]` row is stage 1
- **After:** it is stage 0, and `regen.py` admits a stage of 0 or more where it took a positive integer
- **Cause:** builder discovery
- **Reason:** a kit template may carry an inline block and so does its render, and the renders are stage 1, whose items run at once because their outputs are disjoint; at stage 1 a render could write the old block back over the new one
- **Evidence:** `tools/run-gates/regen.py#check_stage`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-21
- **Made-by:** lease-dShippedRelease
- **Origin:** written
