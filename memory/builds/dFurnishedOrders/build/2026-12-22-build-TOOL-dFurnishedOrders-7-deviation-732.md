# TOOL-dFurnishedOrders-7 deviation 732 — route-repair takes an ask listing and answers before an id is minted

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** `--row` is given with `--id` and `--filed` and prints the rows
- **After:** `--row` with `--asks <file>` and no `--id` prints whether the repair is new, reused or against an open ask, with its claimant key, and `--asks` beside `--id` renders the contradiction's ask
- **Cause:** builder discovery
- **Reason:** the door decides a reuse before it mints, and S1's reader is the one place that may read a repair, so the decision sits in the roles kit
- **Evidence:** `tools/roles/handoff.py#read_open_repair`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
