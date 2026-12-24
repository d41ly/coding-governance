# TOOL-dSteadyBar-12 deviation 18 — section 17's stand-in for an absent timeout is a stub program, since a function of that name is over the lexicon's pin

**Serves:** deviation TOOL-dSteadyBar-12

- **Departs from:** `TOOL-dSteadyBar-12@rev-1` [4. Design, the canary]
- **Hand-off:** spec-to-code
- **Before:** on a host with no timeout, the bounded reap call finds a shell function named timeout that drops three arguments and runs the rest
- **After:** on such a host it finds a stub program of the same name on PATH that does the same, and no function is defined
- **Cause:** builder discovery
- **Reason:** the lexicon counts the function as a verb offender, and its leg would read 1494 over the pin of 1493
- **Evidence:** `tools/run-gates/run-gates.test.sh#scan_pm_bytecode`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-12
- **Made-by:** lease-dSteadyBar
- **Origin:** written
