# TOOL-dLightToll-5 deviation 3 — the files-touched list omits the symbol map, the acceptance ledger and two shared rows of the suites

**Serves:** deviation TOOL-dLightToll-5

- **Departs from:** `TOOL-dLightToll-5@rev-1` [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the checker, the driver, their two suites and both copies of the verbs guide
- **After:** the pass also writes memory/map/generated/symbols.json, with the row of the suite's new helper, and this unit's acceptance ledger, which AC8 asks for; the two suites' rows in memory/project/shell-role.txt and their budgets in tools/run-gates/selftest-budgets.txt are left to the close
- **Cause:** builder discovery
- **Reason:** the codebase-map leg compares the rendered map at the commit, so a new suite function moves it; the two ledgers are shared rows another pass of the build may write, so widening them is the main loop's
- **Evidence:** `memory/project/shell-role.txt`, `tools/run-gates/selftest-budgets.txt`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-5
- **Made-by:** owner
- **Origin:** written
