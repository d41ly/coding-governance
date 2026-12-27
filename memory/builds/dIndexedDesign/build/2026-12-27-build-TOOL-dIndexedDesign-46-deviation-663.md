# TOOL-dIndexedDesign-46 deviation 663 — the bundle read has a bound of its own

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-8` [§2 S22]
- **Hand-off:** spec-to-code
- **Before:** S22 says the bundle wrapper needs no second literal
- **After:** S22 says the bundle wrapper is bounded by its own BUNDLE_TIMEOUT_SECONDS, wide enough for a cold tag index
- **Cause:** review finding
- **Reason:** under the shared bound a clone with a cold tag index was refused every time, and a retry did not warm it
- **Evidence:** `tools/memory-tree/design_lib.py#derive_tag_bundles`
- **Risk:** additive
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
