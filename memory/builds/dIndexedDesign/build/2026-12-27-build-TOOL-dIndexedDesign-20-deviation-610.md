# TOOL-dIndexedDesign-20 deviation 610 — the feature reader takes `rev` ahead of the records already read

**Serves:** deviation TOOL-dIndexedDesign-20

- **Departs from:** `TOOL-dIndexedDesign-20@rev-6` [§2 S1]
- **Hand-off:** spec-to-code
- **Before:** read_feature_designs(root, slug) gains rev as its third argument
- **After:** rev is the third argument and unit 8's landed third argument, held, is keyword-only in use, its one positional caller moved
- **Cause:** builder discovery
- **Reason:** TOOL-dIndexedDesign-8 landed read_feature_designs with held in that place
- **Evidence:** `tools/memory-tree/design_lib.py#read_feature_designs`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-20
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
