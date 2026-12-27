# DEPL-dShippedRelease-13 deviation 867 — an exception is read by the register's function and not by the verb

**Serves:** deviation DEPL-dShippedRelease-13

- **Departs from:** `DEPL-dShippedRelease-13@rev-6` [2, S9]
- **Hand-off:** spec-to-code
- **Before:** The settlement reads an exception through `core.py exceptions`.
- **After:** `read_core_exception` calls the playbook kit's `read_value` and `read_register`, which that verb prints.
- **Cause:** builder discovery
- **Reason:** The verb reads the tree its own kit sits in and takes no other root, and its lines are prose. The functions take the root and honour the same key.
- **Evidence:** `tools/loop/deploy_items.py#read_core_exception`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-13
- **Made-by:** lease-dShippedRelease
- **Origin:** written
