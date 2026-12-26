# TOOL-dIndexedDesign-8 deviation 600 — the two kind tokens join the bindings reader in this pass

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-7` [§2 S1 S2 S6]
- **Hand-off:** spec-to-code
- **Before:** S1 and S6 register the kinds in the registry alone, and S2 reads them through read_bindings, which admits neither token until TOOL-dIndexedDesign-32
- **After:** feature-design and fork join the untyped head of RECORD_KIND_TOKENS here, so TOOL-dIndexedDesign-32 S2 is done and its S1 moves fork to the typed kinds
- **Cause:** builder discovery
- **Reason:** without the two tokens every such record reads malformed, so AC1 to AC4 and AC6 have no population; TOOL-dIndexedDesign-13 took the same course for seams
- **Evidence:** `tools/memory-tree/tree_lib.py#RECORD_KIND_TOKENS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
