# TOOL-dIndexedDesign-20 deviation 615 — the input kinds are read from the loop kit of the repository graded

**Serves:** deviation TOOL-dIndexedDesign-20

- **Departs from:** `TOOL-dIndexedDesign-20@rev-6` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** read_input_kinds(root) resolves the loop kit from here, this kit's own directory
- **After:** it resolves from this kit's place under root, which is that directory in an install and the fixture's own loop row in AC6's plant
- **Cause:** builder discovery
- **Reason:** from the running kit's directory AC6's plant could never hold a row of its own, nor its missing row exit 2
- **Evidence:** `tools/memory-tree/design_lib.py#read_input_kinds`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-20
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
