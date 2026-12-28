# TOOL-dIndexedDesign-11 deviation 656 — the set checks are read by a function the Inventory does not list

**Serves:** deviation TOOL-dIndexedDesign-11

- **Departs from:** `TOOL-dIndexedDesign-11@rev-6` [§4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the Inventory mints derive_set_identity, check_set_records, the --sets flag, the leg and the registry row
- **After:** the Inventory mints read_set_checks of check-playbook.sh too, the one reader of a playbook's set-scoped checks
- **Cause:** builder discovery
- **Reason:** two callers need the same list, so it is read once
- **Evidence:** `tools/unattended/check-playbook.sh#read_set_checks`
- **Risk:** editorial
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-11
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
