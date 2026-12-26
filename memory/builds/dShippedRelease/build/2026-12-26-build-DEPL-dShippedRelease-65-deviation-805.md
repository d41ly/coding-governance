# DEPL-dShippedRelease-65 deviation 805 — derive_marker_findings takes the descriptors its caller holds

**Serves:** deviation DEPL-dShippedRelease-65

- **Departs from:** `DEPL-dShippedRelease-65@rev-3` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 gives the function the signature `derive_marker_findings(root)`.
- **After:** `derive_marker_findings(root, descs)`, the signature of `check_kit_markers` and `check_template_marker` beside it.
- **Cause:** builder discovery
- **Reason:** `derive_version_findings` already holds the descriptors, and a second load of the registry could answer for another set than the one its other checks grade.
- **Evidence:** `tools/govkit/govkit.py#derive_marker_findings`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-65
- **Made-by:** lease-dShippedRelease
- **Origin:** written
