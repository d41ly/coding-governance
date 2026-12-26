# TOOL-dIndexedDesign-13 deviation 559 — every section's lines are held to the grammar

**Serves:** deviation TOOL-dIndexedDesign-13

- **Departs from:** `TOOL-dIndexedDesign-13@rev-6` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5 names a line outside its grammar as a finding in Census, Unmet and Matches alone
- **After:** A line outside its grammar is a finding in every section but Bug classes, and a repeated section or a row whose text is not its match's is one too
- **Cause:** builder discovery
- **Reason:** a sketch, anchor or establishes line that does not parse would hide a component, a path or a row from the tests that read it
- **Evidence:** tools/memory-tree/tree_lib.py#check_reuse_scout
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-13
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
