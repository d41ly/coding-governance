# TOOL-dIndexedDesign-11 deviation 592 — an orphan is never counted as superseded too

**Serves:** deviation TOOL-dIndexedDesign-11

- **Departs from:** `TOOL-dIndexedDesign-11@rev-5` [§2 S3]
- **Hand-off:** spec-to-code
- **Before:** a record whose set line differs from the derived identity is superseded, and one whose run has no piece record is an orphan, so one record could be both
- **After:** an orphan is reported and counted as an orphan alone
- **Cause:** builder discovery
- **Reason:** Its run derives no identity, so there is no list to compare and the remedy the superseded refusal names, recording the set again, cannot clear it
- **Evidence:** tools/unattended/check-playbook.sh#check_set_records
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-11
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
