# TOOL-dIndexedDesign-8 deviation 654 — the boundary check grades a file nobody has written yet, and prints what it cannot grade

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-8` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** S5(f) grades a declared write path outside every Boundary and names no path it leaves ungraded
- **After:** S5(f) grades a root file nobody has written yet too, where its extension says it is a file, and prints every other dotted word that holds no slash as ungraded on the population line
- **Cause:** review finding
- **Reason:** the closing review found an absent root file dropped before the boundary test, with nothing saying so
- **Evidence:** `tools/memory-tree/design_lib.py#check_feature_designs`
- **Risk:** additive
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
