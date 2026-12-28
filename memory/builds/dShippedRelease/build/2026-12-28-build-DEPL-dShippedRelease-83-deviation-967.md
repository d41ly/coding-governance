# DEPL-dShippedRelease-83 deviation 967 — dispose-landing refuses the paths the close now refuses

**Serves:** deviation DEPL-dShippedRelease-83

- **Departs from:** `DEPL-dShippedRelease-83@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 states the path rule for the reader of the field alone.
- **After:** The rule is in test_report_path, which both the reader and dispose-landing ask, so a report that is not directly in the reviews folder of the build files nothing, exit 2, and the refusal names that folder.
- **Cause:** builder discovery
- **Reason:** A second path rule in the reader would let dispose-landing write a value the close then calls forged, on an honest landing.
- **Evidence:** `tools/loop/deploy_items.py#test_report_path`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-83
- **Made-by:** lease-dShippedRelease
- **Origin:** written
