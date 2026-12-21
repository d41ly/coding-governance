# TOOL-dEarlyRed-5 deviation 14 — the suite's new arm grows run-gates.test.sh past its shell-role row, a raise S5 does not name

**Serves:** deviation TOOL-dEarlyRed-5

- **Departs from:** `TOOL-dEarlyRed-5@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S5 raises only the shell-role row of tools/run-gates/run-gates.sh, while S8 adds an arm to tools/run-gates/run-gates.test.sh, which carries a row of its own
- **After:** run-gates.test.sh row raised through ratchet.py widen to its measured 3422 code lines, widen record widen-5, beside the runner row at 3996 under widen-4
- **Cause:** builder discovery
- **Reason:** arm 7c adds 21 code lines to the suite, and a row left at 3401 would red the portability leg at the bar
- **Evidence:** memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-widen-5.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-5
- **Made-by:** lease-dEarlyRed
