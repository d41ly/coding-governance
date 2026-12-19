# TOOL-dEarlyRed-4 deviation 1 — the grant arm's function is writeTouchedSuiteGrants, not admitTouchedSuites

**Serves:** deviation TOOL-dEarlyRed-4

- **Departs from:** `TOOL-dEarlyRed-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the inventory names the steps-1-to-5 function admitTouchedSuites, and AC6 greps gate-guard.js and symbols.json for that name
- **After:** the function is writeTouchedSuiteGrants, so AC6 is observed with that name in both files
- **Cause:** builder discovery
- **Reason:** `admit` is not a verb the lexicon declares (lexicon.py --suggest refuses it), so the spelled name would red the naming predicate P1; `write` is declared and names what the function does, appending grant lines
- **Evidence:** .lexicon.conf@0042a99b:795
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-4
- **Made-by:** lease-dEarlyRed
