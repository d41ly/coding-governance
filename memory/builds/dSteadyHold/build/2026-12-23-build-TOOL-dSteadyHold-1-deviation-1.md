# TOOL-dSteadyHold-1 deviation 1 — the check 20 arms read the indented rows under each check 20 line too

**Serves:** deviation TOOL-dSteadyHold-1

- **Departs from:** `TOOL-dSteadyHold-1@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC2 and S2: the three strings the arms name are found on the gate's own check 20: lines, read by that prefix
- **After:** check_c20_line reads each line opening check 20: and the indented lines that follow it, since ARCH-tOne-2 at lines prints on the indented row under its check 20: line
- **Cause:** builder discovery
- **Reason:** a direct --only 20 run over the c20 fixture prints the duplicate as an indented row beneath the check 20: heading line, so a prefix-only read would red the second arm against a correct gate
- **Evidence:** tools/memory-tree/check-memory-hygiene.test.sh#check_c20_line
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-1
- **Made-by:** lease-dSteadyHold
- **Origin:** written
