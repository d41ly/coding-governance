# TOOL-dIndexedDesign-34 deviation 620 — the loop kit's version line is left to the lander

**Serves:** deviation TOOL-dIndexedDesign-34

- **Departs from:** `TOOL-dIndexedDesign-34@rev-7` [§2 S3, §4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** S3 says KIT_LOOP_VERSION moves and Files touched names loop_lib.py for it
- **After:** the two record-version rows land and the version line stays as it was
- **Cause:** builder discovery
- **Reason:** a kit version line is minted once, by the lander, over every unit that lands with it
- **Evidence:** tools/loop/loop_lib.py#KIT_LOOP_VERSION
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-34
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
