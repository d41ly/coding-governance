# TOOL-dIndexedDesign-16 deviation 670 — the coverage brief names no build for its design read

**Serves:** deviation TOOL-dIndexedDesign-16

- **Departs from:** `TOOL-dIndexedDesign-16@rev-8` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** the brief runs design_lib.py --design --build for the build each clause id names, and takes the view file from the first line
- **After:** the brief runs design_lib.py --design with no build, whose first line names the same view file
- **Cause:** builder discovery
- **Reason:** a clause id names the build that wrote the clause, which the design view need not hold as a chain build, and the build flag refuses one it does not hold, so the lens was told to run a command that refuses
- **Evidence:** `tools/memory-tree/design_lib.py#main`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
