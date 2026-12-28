# TOOL-dIndexedDesign-6 deviation 555 — a ref's specs are read through the kit's one blob reader

**Serves:** deviation TOOL-dIndexedDesign-6

- **Departs from:** `TOOL-dIndexedDesign-6@rev-5` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** S6 and the readiness list read a ref's specs by git ls-tree and one batched git show
- **After:** one git ls-tree per ref, then the blobs in one git cat-file batch through read_blobs_at
- **Cause:** builder discovery
- **Reason:** read_blobs_at is the kit's one reader of a path at a commit and slices the stream by byte size, which a batched show does not mark
- **Evidence:** `tools/memory-tree/design_lib.py#read_agreement_specs`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-6
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
