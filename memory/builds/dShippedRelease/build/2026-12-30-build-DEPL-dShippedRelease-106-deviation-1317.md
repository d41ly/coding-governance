# DEPL-dShippedRelease-106 deviation 1317 — the core item keeps its exit 2 for a field it could not write

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S50, 6 AC27]
- **Hand-off:** spec-to-code
- **Before:** A lost compare-and-swap stops the walk with the setter's own exit, 3.
- **After:** SUPERSEDED by DEPL-dShippedRelease-53, deviation 872: the line ends `not recorded` and the exit is 2. The setter's exits are as the item asks. Nothing was written here.
- **Cause:** builder discovery
- **Reason:** An exit 3 of that item means a bar still runs, so the walk would read a lost write as a wait.
- **Evidence:** `tools/loop/deploy_items.py#write_core_fields`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
