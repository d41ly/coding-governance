# TOOL-dIndexedDesign-16 deviation 538 — the lens reads the clause text from the view file the design verb names

**Serves:** deviation TOOL-dIndexedDesign-16

- **Departs from:** `TOOL-dIndexedDesign-16@rev-7` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** the brief reads each clause a subject spec carries through the design verb of the design parser
- **After:** the brief runs that verb for the build the clause id names, takes the view file from its first line and reads the clause's row of that file
- **Cause:** builder discovery
- **Reason:** the verb prints each clause's id, hash and source and never its text, so a brief that stopped at the verb would leave the lens nothing to compare
- **Evidence:** `tools/memory-tree/design_lib.py#main`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
