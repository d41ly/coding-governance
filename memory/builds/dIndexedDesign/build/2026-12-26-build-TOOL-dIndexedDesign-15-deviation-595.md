# TOOL-dIndexedDesign-15 deviation 595 — the kit version lines stay

**Serves:** deviation TOOL-dIndexedDesign-15

- **Departs from:** `TOOL-dIndexedDesign-15@rev-5` [§2 S9]
- **Hand-off:** spec-to-code
- **Before:** S9 and Files touched move KIT_MEMORY_TREE_VERSION and KIT_LOOP_VERSION in this pass
- **After:** neither line moves, and neither version carrier is written
- **Cause:** builder discovery
- **Reason:** the unit's brief gives the version mint to the lander, so a bump here would be a second mint of one version
- **Evidence:** tools/memory-tree/check-memory-hygiene.sh#KIT_MEMORY_TREE_VERSION
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-15
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
