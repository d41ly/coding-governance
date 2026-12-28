# TOOL-dIndexedDesign-20 deviation 616 — an empty design.reentry is refused only where no earlier revision of the policy file is valid

**Serves:** deviation TOOL-dIndexedDesign-20

- **Departs from:** `TOOL-dIndexedDesign-20@rev-6` [§6 AC4]
- **Hand-off:** spec-to-code
- **Before:** with the empty set committed, --reentry exits 2 naming design.reentry
- **After:** it exits 2 where no valid revision precedes it, and over an earlier valid value the run reads that value, so the arm plants the empty set first
- **Cause:** builder discovery
- **Reason:** policy-file.on-invalid reads the last valid landed revision by default, and that rule is the policy kit's
- **Evidence:** `tools/memory-tree/tree_lib.py#read_policy_value`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-20
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
