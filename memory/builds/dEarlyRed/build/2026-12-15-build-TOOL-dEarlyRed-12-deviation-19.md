# TOOL-dEarlyRed-12 deviation 19 — the shell-role rows, their widen records and the symbol map are left to the main loop, which holds them while unit 13 builds beside this pass

**Serves:** deviation TOOL-dEarlyRed-12

- **Departs from:** `TOOL-dEarlyRed-12@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S7 and S8 re-render memory/map/generated/symbols.json and widen the three shell-role rows through ratchet.py widen in the unit pass, so AC10 holds at the unit commit
- **After:** the pass writes neither the rows, the widen records nor the map; its return reports the measured counts, gate-guard.test.sh 732, unattended.sh 12429 and unattended.test.sh 17901 with no spawn-idiom row moved, for the main loop to widen once both passes land
- **Cause:** builder discovery
- **Reason:** the dispatch declared a write set holding none of memory/project/shell-role.txt, the widen records or the generated map files, because unit 13 holds them in its concurrent pass, and a pass writes no path outside its declared set
- **Evidence:** memory/project/shell-role.txt#tools/unattended/unattended.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-12
- **Made-by:** lease-dEarlyRed
