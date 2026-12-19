# TOOL-dEarlyRed-10 deviation 17 — the suite's shell-role row is widened by the main loop after units 8 and 10 land, not in this pass

**Serves:** deviation TOOL-dEarlyRed-10

- **Departs from:** `TOOL-dEarlyRed-10@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 and AC4: the unit pass sets the shell-role row of tools/unattended/gate-guard.test.sh to its measured count through ratchet.py widen, so the measure equals the row at the unit commit
- **After:** the pass leaves memory/project/shell-role.txt untouched at 699 and reports the measured count, 707, for the main loop to widen after the passes of units 8 and 10 land; no spawn-idiom row of the suite moved
- **Cause:** builder discovery
- **Reason:** the declared write set of this pass omits memory/project/shell-role.txt and the dispatch names the row file as held by the main loop while unit 8 builds beside this one, so a widen here would write outside the declaration and race unit 8 on a shared record
- **Evidence:** memory/project/shell-role.txt@c14719b7e0ff:133
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-10
- **Made-by:** lease-dEarlyRed
