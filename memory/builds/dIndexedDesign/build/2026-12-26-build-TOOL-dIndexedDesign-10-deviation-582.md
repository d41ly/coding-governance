# TOOL-dIndexedDesign-10 deviation 582 — no kit version line moves in this pass

**Serves:** deviation TOOL-dIndexedDesign-10

- **Departs from:** `TOOL-dIndexedDesign-10@rev-6` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** KIT_UNATTENDED_VERSION, KIT_LOOP_VERSION and KIT_MEMORY_TREE_VERSION each move in this unit
- **After:** the three version lines are unmoved, and tools/loop/loop_lib.py and tools/memory-tree/check-memory-hygiene.sh are untouched
- **Cause:** builder discovery
- **Reason:** A kit version line is the lander's to mint, as this unit's brief states, so a pass that moved one would mint a version no landing carries
- **Evidence:** tools/unattended/unattended.sh#KIT_UNATTENDED_VERSION
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-10
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
