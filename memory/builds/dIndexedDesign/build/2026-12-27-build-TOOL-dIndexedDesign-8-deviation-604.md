# TOOL-dIndexedDesign-8 deviation 604 — the decompose fixture holds a case per state of a criterion, and plants its own policy file

**Serves:** deviation TOOL-dIndexedDesign-8

- **Departs from:** `TOOL-dIndexedDesign-8@rev-7` [§2 S10]
- **Hand-off:** spec-to-code
- **Before:** --decompose-fixture writes the cases section 6 names, whose AC4 and AC6 then edit the fixture by hand
- **After:** each edited state is a plant of its own, the three design.forks values among them, and four faults no criterion names are planted: unclaimed-unit, foreign-party, boundary-wide and fork-stray
- **Cause:** builder discovery
- **Reason:** a harness that edits a plant proves the edit and not the case, every check is owed its plant, and the write guard refuses a shell write of a policy file
- **Evidence:** `tools/memory-tree/design_lib.py#DECOMPOSE_PLANTS`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-8
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
