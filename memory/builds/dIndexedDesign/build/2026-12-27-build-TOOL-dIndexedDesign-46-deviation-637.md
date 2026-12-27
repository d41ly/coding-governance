# TOOL-dIndexedDesign-46 deviation 637 — several items were landed by earlier passes, so they needed no code

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-6` [§2 S3, S12, S13, S15, S17, S18]
- **Hand-off:** spec-to-code
- **Before:** each names a file it edits
- **After:** S3's fields, table entry and registry row, S15's definition shapes, S12's kept row, S13's kit descriptor and S17 and S18 were in place; this pass adds S15's arms, the one writer behind S3 and the README bullet of S13, and leaves record-kinds.toml, tree_lib.py and the kit descriptor as they stood
- **Cause:** builder discovery
- **Reason:** the pass of TOOL-dIndexedDesign-38 landed S27 and S10 of its own spec in the form these items state
- **Evidence:** tools/memory-tree/tree_lib.py#check_symbol_defined
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
