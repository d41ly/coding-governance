# TOOL-dSteadyBar-10 deviation 16 — AC4's stub ps prints nothing, so its red case reads unknown with the exit code read or not

**Serves:** deviation TOOL-dSteadyBar-10

- **Departs from:** `TOOL-dSteadyBar-10@rev-3` [6. Acceptance criteria, AC4]
- **Hand-off:** spec-to-code
- **Before:** AC4 is red when the exit code is not read, and an empty snapshot goes to awk as a census
- **After:** the function as designed, which meets AC4; its red case is observed with a ps that prints the real rows and then exits 1
- **Cause:** builder discovery
- **Reason:** awk over an empty snapshot finds no PID column and prints unknown too, so a function that ignores the exit code passes AC4 as written; with rows printed before the exit 1 it prints a number, and the built function prints unknown
- **Evidence:** `tools/run-gates/run-gates.sh#measure_foreign`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-10
- **Made-by:** lease-dSteadyBar
- **Origin:** written
