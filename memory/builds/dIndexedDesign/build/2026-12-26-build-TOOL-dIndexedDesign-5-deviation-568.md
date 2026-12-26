# TOOL-dIndexedDesign-5 deviation 568 — the loop kit's version line does not move

**Serves:** deviation TOOL-dIndexedDesign-5

- **Departs from:** `TOOL-dIndexedDesign-5@rev-6` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** S8 says KIT_LOOP_VERSION moves and Files touched names loop_lib.py for it
- **After:** loop.toml's witness moved and loop_lib.py is unchanged
- **Cause:** builder discovery
- **Reason:** The build brief keeps every kit version line for the lander to mint
- **Evidence:** tools/loop/loop_lib.py#KIT_LOOP_VERSION
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-5
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
