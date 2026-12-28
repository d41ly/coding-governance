# TOOL-dIndexedDesign-10 deviation 655 — the arms of the playbook and driver suites moved their floors

**Serves:** deviation TOOL-dIndexedDesign-10

- **Departs from:** `TOOL-dIndexedDesign-10@rev-7` [§7 Gates]
- **Hand-off:** spec-to-code
- **Before:** the New arm lines of the playbook suite and the driver suite say their floor field is none
- **After:** both suites raised their assertion floor with the arms, the driver suite the floor of its third shard too
- **Cause:** builder discovery
- **Reason:** the new cases are counted assertions, so the floors follow them
- **Evidence:** `tools/unattended/check-playbook.test.sh#FLOOR_ASSERTIONS`
- **Risk:** editorial
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-10
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
