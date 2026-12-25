# TOOL-aQueuedLanding-2 deviation 6 — one helper function and one constant the inventory does not list

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-1 [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** two functions, two constants, the plant and the flag
- **After:** those, and check_door_kits and GREEN_STATUSES
- **Cause:** builder discovery
- **Reason:** a fourth plant needs the sibling-kit check that three plants each spelled out, and a third reader needs the two green statuses, so each now has one home
- **Evidence:** tools/memory-tree/build_records.py#check_door_kits, tools/memory-tree/build_records.py#GREEN_STATUSES
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
