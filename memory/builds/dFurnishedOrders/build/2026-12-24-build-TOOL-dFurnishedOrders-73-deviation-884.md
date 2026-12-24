# TOOL-dFurnishedOrders-73 deviation 884 — the code slot's cut line gives a command that runs, not the query S4 of its unit spells

**Serves:** deviation TOOL-dFurnishedOrders-73

- **Departs from:** `TOOL-dFurnishedOrders-17@rev-7` [S4]
- **Hand-off:** spec-to-code
- **Before:** the cut line names the query that lists the rest, `python code_record.py neighbourhood <path>…`, its script a bare name
- **After:** the line gives the script by its path from the repository root and each seed path quoted, ends the command at the last path shown and counts the others after it as text
- **Cause:** builder discovery
- **Reason:** item M9 of the closing diff review: the command as spelled names no file, and its elision mark is read as a path. The spec is CLOSED, so its sentence is recorded here and not edited
- **Evidence:** `tools/roles/roles_lib.py#render_code_slot`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** new unit TOOL-dFurnishedOrders-73
- **Caused-by:** TOOL-dFurnishedOrders-73
- **Made-by:** owner
- **Origin:** written
