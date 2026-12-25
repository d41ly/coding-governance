# TOOL-dSteadyBar-7 deviation 11 — the bypass arm's six red lines need a landed default branch, which AC1's excerpt does not name

**Serves:** deviation TOOL-dSteadyBar-7

- **Departs from:** `TOOL-dSteadyBar-7@rev-1` [6. Acceptance criteria, AC1]
- **Hand-off:** spec-to-code
- **Before:** an excerpt holding the setup and check_byp_refused prints six FAIL lines when the kits sit in $WORK
- **After:** the change as designed; that excerpt alone prints five, and six once main is pushed first, as AC1 of the suite does in a whole run
- **Cause:** builder discovery
- **Reason:** on a first push the remote has no main tip, so the hook reads no policy at it and the arm's R push lands; the refusal of that push is the sixth line
- **Evidence:** .githooks/pre-push.runlog.test.sh#check_byp_refused
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyBar under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyBar-7
- **Made-by:** lease-dSteadyBar
- **Origin:** written
