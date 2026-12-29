# TOOL-aNamedLanding-2 deviation 8 — the arms of the unread declaration, and a rule that reads the library

**Serves:** deviation TOOL-aNamedLanding-2

- **Departs from:** `TOOL-aNamedLanding-2@rev-2` [§7]
- **Hand-off:** spec-to-code
- **Before:** section 7 names three new arms, and the driver suite's rule on bounded remote reads covers the driver and the gate
- **After:** each of the three suites gains an arm over a default branch that moved inside the bare remote alone, with and without a declaration. The rule reads `tools/unattended/lib-unattended.sh` too and admits there `run_history_remote` and the one line of `read_declared_tip` whose runner is its first argument. The floors rise by the assertions added
- **Cause:** review finding
- **Reason:** findings M3 and M5 of the closing review's round 1 report: no arm covered the state, and the rule no longer read the network call this unit put in the library
- **Evidence:** the rule red with that line changed to `GIT ls-remote`, where the rule before this pass stays green
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-2 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-2
- **Made-by:** owner
- **Origin:** written
