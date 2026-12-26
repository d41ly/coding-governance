# TOOL-dIndexedDesign-13 deviation 558 — the seams kind token is added here

**Serves:** deviation TOOL-dIndexedDesign-13

- **Departs from:** `TOOL-dIndexedDesign-13@rev-6` [§3 Edges]
- **Hand-off:** spec-to-code
- **Before:** The seams token of RECORD_KIND_TOKENS and its line in the kind list of the hygiene guide are left to TOOL-dIndexedDesign-33
- **After:** RECORD_KIND_TOKENS holds seams as an untyped kind, and the hygiene guide's kind list names it
- **Cause:** builder discovery
- **Reason:** read_bindings reads a record under a token outside the tuple as malformed, so AC1 to AC5 have no population without it; TOOL-dIndexedDesign-33 S1 is served by this pass
- **Evidence:** tools/memory-tree/tree_lib.py#read_bindings
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-13
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
