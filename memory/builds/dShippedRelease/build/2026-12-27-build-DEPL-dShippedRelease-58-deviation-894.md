# DEPL-dShippedRelease-58 deviation 894 — the join asks for one row and for that row to run the item's verb

**Serves:** deviation DEPL-dShippedRelease-58

- **Departs from:** `DEPL-dShippedRelease-58@rev-4` [2, S4]
- **Hand-off:** spec-to-code
- **Before:** `check-wired` fails on an item that has no `--deploy` verb or no adapter row.
- **After:** It also fails on an item two rows serve and on a row whose `run` is not that item's `--deploy` verb, and refuses a definition with no item of the step.
- **Cause:** builder discovery
- **Reason:** AC3 asks for exactly one row that names the verb, and the state S2 repairs, a row that ran the lander alone, has a row and passes the rule as written.
- **Evidence:** `tools/loop/deploy_items.py#check_deploy_items_wired`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-58
- **Made-by:** lease-dShippedRelease
- **Origin:** written
