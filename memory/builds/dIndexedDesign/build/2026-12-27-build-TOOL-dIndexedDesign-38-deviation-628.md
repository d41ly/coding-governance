# TOOL-dIndexedDesign-38 deviation 628 — the policy resolver has three callers in the driver, not four

**Serves:** deviation TOOL-dIndexedDesign-38

- **Departs from:** `TOOL-dIndexedDesign-38@rev-8` [§2 S12, §6 AC9]
- **Hand-off:** spec-to-code
- **Before:** the reads of units 1, 2, 3 and 16 each call resolve_policy_kit, so the count finds the definition and four call sites
- **After:** the reads of units 1, 2 and 16 call it; the read of review.design, unit 3, goes through the loop kit
- **Cause:** builder discovery
- **Reason:** the landed read of review.design is the loop kit breakpoints verb, which finds the policy kit itself, so the driver resolves none for it
- **Evidence:** tools/unattended/unattended.sh#read_design_review
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-38
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
