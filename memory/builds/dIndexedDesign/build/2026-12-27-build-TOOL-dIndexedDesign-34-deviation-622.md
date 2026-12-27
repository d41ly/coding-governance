# TOOL-dIndexedDesign-34 deviation 622 — the repeatable fields and their plant are minted here

**Serves:** deviation TOOL-dIndexedDesign-34

- **Departs from:** `TOOL-dIndexedDesign-34@rev-7` [§4 Inventory, §4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Inventory mints two tuple members, two table rows and two version rows, and no function, constant or table key
- **After:** the table rows also carry the repeatable key, read and written as TOOL-dIndexedDesign-43 S1 to S3 and TOOL-dIndexedDesign-53 S14 state, and the typed-kinds plant gains the constant REPEAT_FIELDS and the helpers derive_field_pairs and check_repeat_plant
- **Cause:** builder discovery
- **Reason:** the preamble of section 2 lands that set in this pass's commit, and TOOL-dIndexedDesign-43 reads its criteria at that commit, one of which is the plant's
- **Evidence:** tools/memory-tree/build_records.py#check_repeat_plant
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-34
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
