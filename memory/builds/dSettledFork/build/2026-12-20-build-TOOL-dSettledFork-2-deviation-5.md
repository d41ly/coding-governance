# TOOL-dSettledFork-2 deviation 5 — the hold test reads every decision row and finds the ask's own itself

**Serves:** deviation TOOL-dSettledFork-2

- **Departs from:** `TOOL-dSettledFork-2@rev-2` [4. Design, The mandated-ask hold]
- **Hand-off:** spec-to-code
- **Before:** `check_hold_decision` takes the rows `id_rows` matches to the ask
- **After:** it takes every decision row and the ask id, and calls `id_rows` inside
- **Cause:** builder discovery
- **Reason:** A pick settles an earlier row of the same whole item text, and where the legacy row names the ask in its reason alone the settling pick need not name it. Handed the matched rows only, the function would miss that pick and admit a settled row as a hold.
- **Evidence:** `tools/unattended/unattended.sh#check_hold_decision`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-2
- **Made-by:** lease-dSettledFork
- **Origin:** written
