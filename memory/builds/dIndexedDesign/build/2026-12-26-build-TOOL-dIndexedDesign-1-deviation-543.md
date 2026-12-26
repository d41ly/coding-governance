# TOOL-dIndexedDesign-1 deviation 543 — the audit-pin mode reads the render's own readers and renders nothing

**Serves:** deviation TOOL-dIndexedDesign-1

- **Departs from:** `TOOL-dIndexedDesign-1@rev-9` [§4 The audit-pin mode]
- **Hand-off:** spec-to-code
- **Before:** the mode plans the tree as --check does and takes the build and its records from that plan
- **After:** it takes the build from the collect the plan starts with and that folder's records from read_bindings, the same two reads, and renders no artifact
- **Cause:** builder discovery
- **Reason:** plan returns its artifacts and not its builds, and rendering every readme would cost a dispatch the whole render for no value the mode prints
- **Evidence:** `tools/memory-tree/gen_build_index.py#cmd_audit_pins`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-1
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
