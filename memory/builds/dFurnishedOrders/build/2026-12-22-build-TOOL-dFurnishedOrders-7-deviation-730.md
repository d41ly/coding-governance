# TOOL-dFurnishedOrders-7 deviation 730 — the auto-filers' prefix was already the caller's, so the views' lines take it too

**Serves:** deviation TOOL-dFurnishedOrders-7

- **Departs from:** `TOOL-dFurnishedOrders-7@rev-7` [§4 The door]
- **Hand-off:** spec-to-code
- **Before:** `write_ask_rows` prints the literal `gates-green:`, which becomes its caller's verb name
- **After:** that function already read `ASK_SAY`; `--repaired` sets it, and `write_ask_views`, whose lines still spelled `gates-green:`, reads it too
- **Cause:** builder discovery
- **Reason:** TOOL-dFreeFlow-3 had made the prefix a caller's variable since the spec's base, and the views' lines named the wrong verb
- **Evidence:** `tools/unattended/unattended.sh#write_ask_views`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-7
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
