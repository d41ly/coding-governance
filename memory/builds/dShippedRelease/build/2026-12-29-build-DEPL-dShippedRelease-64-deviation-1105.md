# DEPL-dShippedRelease-64 deviation 1105 — the arm of the shipped check types its own shapes, since it cannot read the deployer's table

**Serves:** deviation DEPL-dShippedRelease-64

- **Departs from:** `DEPL-dShippedRelease-64@rev-4` [7 Gates]
- **Hand-off:** spec-to-code
- **Before:** The new arm is the shape table of DEPL-dShippedRelease-63, so that one list of shapes grades both ends.
- **After:** The arm in check-receipt.py types the shapes it needs, among them a bare token, a scheme in capitals, a second address and an ssh password. Every row of PUBLIC_REMOTE_PLANTS was read through check_release_field by a probe of this pass, and no arm does so yet.
- **Cause:** builder discovery
- **Reason:** check-receipt.py ships to an adopter, where the deployer's suite is absent, and that suite is held by another unit of this pass. DEPL-dShippedRelease-98 is the unit that makes one table grade both ends.
- **Evidence:** `tools/run-gates/check-receipt.py#check_source_arms`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-64
- **Made-by:** lease-dShippedRelease
- **Origin:** written
