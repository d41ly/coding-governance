# TOOL-dIndexedDesign-42 deviation 624 — the findings of one run count on, and the unrecorded plant holds three of them

**Serves:** deviation TOOL-dIndexedDesign-42

- **Departs from:** `TOOL-dIndexedDesign-42@rev-3` [§2 S3, S4]
- **Hand-off:** spec-to-code
- **Before:** each finding names the build's next free fork number, and the fork-unrecorded plant is the one-fork case
- **After:** the findings of one run are numbered on from the next number free on disk, tracked or not, in print order, and the plant holds one recorded fork beside three unrecorded forks of two units
- **Cause:** builder discovery
- **Reason:** TOOL-dIndexedDesign-53 S4, S13 and AC10 put both in this pass; naming one number in each finding would send a hand writer into the collision this unit removes
- **Evidence:** tools/memory-tree/design_lib.py#write_decompose_fixture
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-42
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
