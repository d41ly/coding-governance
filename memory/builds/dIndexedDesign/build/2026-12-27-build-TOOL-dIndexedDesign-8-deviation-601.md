# TOOL-dIndexedDesign-8 deviation 601 — SPEC_FORK_RECORD_CUTOFF ships blank in this repository's conf

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-7` [§2 S12]
- **Hand-off:** spec-to-code
- **Before:** S12 sets the key in this repository's conf strictly ahead of the corpus
- **After:** the key is blank in the conf and in the example, with its blank ledger row and widen record; only the fixture confs arm it
- **Cause:** builder discovery
- **Reason:** the spec's own Edges and Files touched, and TOOL-dIndexedDesign-40 S2 and S5, ask for the blank key, so the two statements of the spec cannot both hold
- **Evidence:** `.memory-tree.conf#SPEC_FORK_RECORD_CUTOFF`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
