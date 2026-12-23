# TOOL-dFurnishedOrders-37 deviation 855 — the posture reader keeps a cause its verb prints on stdout

**Serves:** deviation TOOL-dFurnishedOrders-37

- **Departs from:** `TOOL-dFurnishedOrders-37@rev-8` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Every cause of unit 34 keeps its words but one, with the runner's why read as it stands
- **After:** Where the runner answers only an exit code and stdout holds a line, run_posture_reader names that line as the cause
- **Cause:** builder discovery
- **Reason:** The runner reads stderr alone for a failed run, and a refusal printed on stdout is a landed case of the roles suite that would have lost its words
- **Evidence:** `tools/roles/roles_lib.py#derive_attended`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-37
- **Made-by:** owner
- **Origin:** written
