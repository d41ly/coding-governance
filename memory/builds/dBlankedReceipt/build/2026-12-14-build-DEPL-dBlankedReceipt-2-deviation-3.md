# DEPL-dBlankedReceipt-2 deviation 3 — the [[command]] table's reader is the loop kit's factories, not govkit

**Serves:** deviation DEPL-dBlankedReceipt-2

- **Departs from:** `DEPL-dBlankedReceipt-2@rev-2` [4. Design, Inventory of the tables and their keys]
- **Hand-off:** spec-to-code
- **Before:** the inventory estimates govkit.py as the reader of the top-level command key and the command table's run and verb, and section 5 pins eleven reader files from that inventory, regen.py among them
- **After:** command, run and verb cite tools/loop/factories.py, whose check_commands reads every [[command]] row; generated and regenerate cite govkit.py, so regen.py is cited by no key and the distinct readers are again eleven, factories.py in and regen.py out
- **Cause:** builder discovery
- **Reason:** govkit.py never reads a [[command]] row: its command reads are the hole discharge and the gate-runner seed; the builder confirms each reader by reading it, as section 4 asks, and S4's liveness check grades the cited file
- **Evidence:** tools/loop/factories.py#check_commands
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dBlankedReceipt under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dBlankedReceipt-2
- **Made-by:** lease-dBlankedReceipt
