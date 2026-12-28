# TOOL-dIndexedDesign-46 deviation 652 — the edges-agreement case is left to the driver suite's holder

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-7` [§7 Gates]
- **Hand-off:** spec-to-code
- **Before:** the closing review's M3 adds the fenced heading and the bare Non-goals title to the edges-agreement case as well as to contract 4
- **After:** contract 4 of marker-contract.test.sh holds both over the Python and the shell reader, and the edges-agreement case is unchanged
- **Cause:** builder discovery
- **Reason:** that case sits in the driver suite, which the other half of the round holds, and contract 4 hands both readers the same two documents
- **Evidence:** tools/memory-tree/design_lib.py#read_spec_headings
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
