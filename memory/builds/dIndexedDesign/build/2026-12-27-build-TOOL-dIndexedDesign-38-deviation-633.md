# TOOL-dIndexedDesign-38 deviation 633 — several repairs were landed by earlier passes, so they needed no code

**Serves:** deviation TOOL-dIndexedDesign-38

- **Departs from:** `TOOL-dIndexedDesign-38@rev-8` [§2 S12, S13, S24]
- **Hand-off:** spec-to-code
- **Before:** the reader of a ref, the twins of the section heading and the refusals of the policy read are left to write
- **After:** the twins were already right, so S24 adds rows to the contract alone; the ref reader already took its bodies in one call, so S13 moved only the tree listing; S1, S5 to S8, S18, S30, S32 to S34 and S36 needed no code
- **Cause:** builder discovery
- **Reason:** the passes of the units they land on, and of units 40, 41 and 53, had landed them
- **Evidence:** tools/memory-tree/design_lib.py#read_agreement_specs
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-38
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
