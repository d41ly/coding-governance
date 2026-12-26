# TOOL-dIndexedDesign-4 deviation 566 — the legacy phrase is read with its line breaks folded, so a wrapped spelling now owes a reuse entry

**Serves:** deviation TOOL-dIndexedDesign-4

- **Departs from:** `TOOL-dIndexedDesign-4@rev-5` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** S6 and Migration say the legacy reading returns what the phrase search did on every spec of the tree, so the owed population holds
- **After:** S1 is built: the phrase is read as check 12 cuts its probe blob, lines joined, so no spec that owed is lost and each spec whose phrase wraps a line is gained
- **Cause:** builder discovery
- **Reason:** the raw search missed a phrase broken over two lines; unjoined, the spec of this unit would itself be lost, its phrase wrapping before the terms and standing whole only after them, so S1 and the population claim cannot both hold
- **Evidence:** `tools/memory-tree/design_lib.py#read_spec_reuse`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-4
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
