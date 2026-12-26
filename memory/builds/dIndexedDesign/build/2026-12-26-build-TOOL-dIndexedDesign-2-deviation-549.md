# TOOL-dIndexedDesign-2 deviation 549 — the overlaps verb closes with a counts line

**Serves:** deviation TOOL-dIndexedDesign-2

- **Departs from:** `TOOL-dIndexedDesign-2@rev-6` [§6 AC1]
- **Hand-off:** spec-to-code
- **Before:** the overlaps verb prints exactly the pair rows
- **After:** it prints the pair rows and then one design-lib counts line: subjects, live designs, unit pairs, and those unacknowledged, with a LIVE side apart
- **Cause:** builder discovery
- **Reason:** the kickoff block needs the LIVE count S4 asks for, and an empty answer would not say what was read
- **Evidence:** `tools/memory-tree/design_lib.py#run_overlaps_verb`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-2
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
