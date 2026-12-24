# TOOL-dSteadyHold-1 deviation 2 — the act-equal arm is a kit defect in build_records.py, a file the estimate does not list

**Serves:** deviation TOOL-dSteadyHold-1

- **Departs from:** `TOOL-dSteadyHold-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched: the suite, the conf example, and check-memory-hygiene.sh only where S4 finds an engine defect
- **After:** build_records.py check_shape_run_fields admits Origin beside Made-by on an act form, so the act-equal plant writes its record and prints exists memory/builds/bFix/build/
- **Cause:** builder discovery
- **Reason:** shape_run.py --fixture --plant act-equal printed refused shape-run: Origin is outside the act form fields twice and wrote nothing: the door writes Origin on every typed record and the act form check exempted only Made-by
- **Evidence:** tools/memory-tree/build_records.py#check_shape_run_fields
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-1
- **Made-by:** lease-dSteadyHold
- **Origin:** written
