# TOOL-dIndexedDesign-3 deviation 597 — the kit version line stays

**Serves:** deviation TOOL-dIndexedDesign-3

- **Departs from:** `TOOL-dIndexedDesign-3@rev-7` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** S8 and Files touched move KIT_LOOP_VERSION in this pass
- **After:** the line does not move, and tools/loop/loop_lib.py is not written
- **Cause:** builder discovery
- **Reason:** the unit's brief gives the version mint to the lander, so a bump here would be a second mint of one version
- **Evidence:** tools/loop/loop_lib.py#KIT_LOOP_VERSION
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-3
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
