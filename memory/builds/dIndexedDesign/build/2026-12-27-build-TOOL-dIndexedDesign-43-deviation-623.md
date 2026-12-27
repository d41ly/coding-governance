# TOOL-dIndexedDesign-43 deviation 623 — S1 to S3 and the plant landed one unit earlier, so this pass lands the blank-field rule alone

**Serves:** deviation TOOL-dIndexedDesign-43

- **Departs from:** `TOOL-dIndexedDesign-43@rev-3` [§4 Evidence, Rollout, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the factory refuses every repeated key, the typed-kinds plant writes each kind with a Caused-by field and reads no field, and S1 to S3 go live at this pass, order 11
- **After:** S1 to S3 and the plant that reads both kinds back were already in the tree from the pass commit of TOOL-dIndexedDesign-34, so this pass adds what section 5 states and the tree did not hold: a repeatable field whose every line is blank reads as missing, with its arm in the plant
- **Cause:** builder discovery
- **Reason:** TOOL-dIndexedDesign-53 S2 and S14 rule the act ahead, and a required repeatable field of blank lines alone was admitted as a list of empty strings
- **Evidence:** tools/memory-tree/build_records.py#check_repeat_plant
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-43
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
