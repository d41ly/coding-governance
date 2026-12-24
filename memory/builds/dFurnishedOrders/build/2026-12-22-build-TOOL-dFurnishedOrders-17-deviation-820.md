# TOOL-dFurnishedOrders-17 deviation 820 — the reuse audit homes the record reader in the wrong kit

**Serves:** deviation TOOL-dFurnishedOrders-17

- **Departs from:** `TOOL-dFurnishedOrders-17@rev-5` [10. Reuse audit]
- **Hand-off:** spec-to-code
- **Before:** Section 10 names the memory-tree kit's record reader
- **After:** The slot resolves code_record.py in the playbook kit, as S3 says
- **Cause:** builder discovery
- **Reason:** The two sections disagree, and the file sits in the playbook kit
- **Evidence:** `tools/playbook/code_record.py#print_neighbourhood`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-17
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
