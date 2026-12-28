# TOOL-dIndexedDesign-38 deviation 631 — the overlap record gains two keyed fields

**Serves:** deviation TOOL-dIndexedDesign-38

- **Departs from:** `TOOL-dIndexedDesign-38@rev-8` [§2 S10]
- **Hand-off:** spec-to-code
- **Before:** the per-kind row of overlap holds the fields the grammar of TOOL-dIndexedDesign-2 spells
- **After:** it requires Policy, the value of design.overlap, and Read at, the commit read; the writer prints both as keyed lines in place of its one prose line, and the pair rows stay unkeyed
- **Cause:** builder discovery
- **Reason:** that grammar spells no keyed field and a typed kind needs one; these are the two names TOOL-dIndexedDesign-46 S3 gives, so its pass finds them in place
- **Evidence:** tools/memory-tree/design_lib.py#write_overlap_record
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-38
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
