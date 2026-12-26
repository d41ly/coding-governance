# TOOL-dIndexedDesign-10 deviation 586 — the repeat fact admits only the resolver's own line

**Serves:** deviation TOOL-dIndexedDesign-10

- **Departs from:** `TOOL-dIndexedDesign-10@rev-6` [§2 S4]
- **Hand-off:** spec-to-code
- **Before:** a non-zero exit of the resolver fails the repeat fact
- **After:** an exit of 0 passes it only beside the one line playbook: and the path; a block naming no path, a run past its bound and an unattended kit that holds no such leg each fail it by a reason of their own
- **Cause:** builder discovery
- **Reason:** A playbook leg older than the resolver ignores the flag, grades the whole tree and exits 0, so the exit alone would pass a path nobody resolved
- **Evidence:** tools/loop/placement.py#check_playbook_record
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-10
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
