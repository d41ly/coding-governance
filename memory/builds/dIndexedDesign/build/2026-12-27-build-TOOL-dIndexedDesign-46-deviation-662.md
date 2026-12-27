# TOOL-dIndexedDesign-46 deviation 662 — the symbol check reads definitions by the language's own parser

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-8` [§2 S15]
- **Hand-off:** spec-to-code
- **Before:** S15 lists the symbol shapes and says the pass left tree_lib.py as it stood
- **After:** S15 says a Python definition is read by the ast module and the shell and script shapes are the widened ones of check_symbol_defined, the closing review's fix pass having rewritten it
- **Cause:** review finding
- **Reason:** the closing review found ordinary definitions denied
- **Evidence:** `tools/memory-tree/tree_lib.py#check_symbol_defined`
- **Risk:** additive
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
