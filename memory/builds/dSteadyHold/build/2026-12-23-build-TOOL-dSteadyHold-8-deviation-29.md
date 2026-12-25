# TOOL-dSteadyHold-8 deviation 29 — the ungraded-line count prints on a failing check alone

**Serves:** deviation TOOL-dSteadyHold-8

- **Departs from:** `TOOL-dSteadyHold-8@rev-1` [5. Production-readiness checklist]
- **Hand-off:** spec-to-code
- **Before:** a skipped cell line is counted on the check's summary, so the narrowing is visible
- **After:** a check that fails prints a not graded line with the count, and a clean check prints nothing
- **Cause:** builder discovery
- **Reason:** the check has no summary, and the K2 AC6 and F9 arms require a clean check to print nothing
- **Evidence:** skills/session-kickoff/manifest-check.sh#check_card
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-8
- **Made-by:** lease-dSteadyHold
- **Origin:** written
