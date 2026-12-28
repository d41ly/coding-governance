# TOOL-dIndexedDesign-42 deviation 625 — the suite that grades the decompose plants moves with them

**Serves:** deviation TOOL-dIndexedDesign-42

- **Departs from:** `TOOL-dIndexedDesign-42@rev-3` [§4 Files touched, §7 Gates]
- **Hand-off:** spec-to-code
- **Before:** the pass writes tools/memory-tree/design_lib.py alone, and the new arm is the plant in that file
- **After:** the pass also writes tools/memory-tree/check-memory-hygiene.test.sh: the fork-unrecorded row takes the new finding text and its count, and the fork-two-units plant gains its row
- **Cause:** builder discovery
- **Reason:** the plant loop of the memory-hygiene suite is what runs these plants, so its old row would red on the new count, and a plant no row names is graded by nothing
- **Evidence:** tools/memory-tree/check-memory-hygiene.test.sh#run_dcp
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-42
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
