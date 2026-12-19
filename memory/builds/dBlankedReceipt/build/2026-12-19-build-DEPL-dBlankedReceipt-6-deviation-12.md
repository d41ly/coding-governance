# DEPL-dBlankedReceipt-6 deviation 12 — the fixture block keeps section 4's semicolon lists, where S2 asks for one step per line

**Serves:** deviation DEPL-dBlankedReceipt-6

- **Departs from:** `DEPL-dBlankedReceipt-6@rev-1` [§2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 says the fixture block holds one step per line with no && chain, while the §4 case text it is designed by joins steps with semicolons on several lines
- **After:** the §4 case text as spelled: no && chain, every commit call on its own line, and short steps joined by semicolons
- **Cause:** builder discovery
- **Reason:** the two statements cannot both hold literally; set -e sees every member of a semicolon list, so S2's purpose, that no failed step runs on, is met, and §4 asks the builder to keep the lines the §6 plants key on as written
- **Evidence:** tools/memory-tree/check-memory-hygiene.test.sh#run_lookup_case
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-6
- **Made-by:** owner
- **Origin:** written
