# TOOL-dIndexedDesign-1 deviation 541 — the hand-off is graded in every build, and a terminal unit of the roster is left out of it

**Serves:** deviation TOOL-dIndexedDesign-1

- **Departs from:** `TOOL-dIndexedDesign-1@rev-9` [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** the arms grade each unit check_design_exit grades, which reads a unit's state only where the design view names the build and coverage is read, and there reads terminal units too
- **After:** the units are graded in every build, a build with no coverage included, and at the move into BUILDING a unit whose spec reads CLOSED or WONTDO is not handed off, while the one unit a dispatch names is graded whatever it reads
- **Cause:** builder discovery
- **Reason:** the acceptance criteria run in a fixture repository no design view names, and section 4 Migration counts non-terminal specs alone; a closed unit is handed to no build
- **Evidence:** `tools/unattended/unattended.sh#check_design_exit`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-1
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
