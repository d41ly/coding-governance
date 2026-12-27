# TOOL-dIndexedDesign-20 deviation 611 — the revision binding reads every record of the build and not its home names alone

**Serves:** deviation TOOL-dIndexedDesign-20

- **Departs from:** `TOOL-dIndexedDesign-20@rev-6` [§2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 reads each file of build/ at its home name, and also has a misnamed feature-design record refused at either binding
- **After:** the revision binding reads each record tree_lib.record_paths selects under the build at that commit, picks by the first Serves line, and refuses one off its home name
- **Cause:** builder discovery
- **Reason:** a reader of home names alone never sees the misnamed record it is to refuse, and a feature would read as added
- **Evidence:** `tools/memory-tree/design_lib.py#read_kind_records_at`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-20
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
