# DEPL-dShippedRelease-73 deviation 944 — a report's path is confined to the folder of its build, and dispose-landing refuses the path the close would refuse

**Serves:** deviation DEPL-dShippedRelease-73

- **Departs from:** `DEPL-dShippedRelease-73@rev-5` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 tests the report path with git cat-file -e alone, which a folder passes too.
- **After:** test_report_path wants a path from the root, under the build's folder, with no empty, dot or dot-dot part and no colon, backslash or control character, and the object there has to be a file. dispose-landing asks it before it files anything, exit 2.
- **Cause:** builder discovery
- **Reason:** The path comes from a field any session can write. A disposal given ./memory or a backslash would record a value that the close then calls forged, on an honest landing. DEPL-dShippedRelease-83 confines the path further, in this one function.
- **Evidence:** `tools/loop/deploy_items.py#test_report_path`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-73
- **Made-by:** lease-dShippedRelease
- **Origin:** written
