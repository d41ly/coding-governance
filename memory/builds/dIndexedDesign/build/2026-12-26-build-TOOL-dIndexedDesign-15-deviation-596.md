# TOOL-dIndexedDesign-15 deviation 596 — the unsummarised row is taken out by hand

**Serves:** deviation TOOL-dIndexedDesign-15

- **Departs from:** `TOOL-dIndexedDesign-15@rev-5` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** S8 has policy.py lists --write drain design.streams-when from tools/policy/unsummarised-keys.txt
- **After:** the one row is deleted by hand to the bytes that writer would leave, and the list is not rendered in this pass
- **Cause:** builder discovery
- **Reason:** lists --write writes nothing while legacy-homes.txt lacks the TIER2_PATHS site of .memory-tree.conf, a row an earlier unit left owed and no write adds
- **Evidence:** tools/policy/unsummarised-keys.txt
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-15
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
