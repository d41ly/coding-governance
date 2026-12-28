# TOOL-aSparedStart-3 deviation 3 — a cut-off line cuts its seconds down to one decimal and never rounds them up

**Serves:** deviation TOOL-aSparedStart-3

- **Departs from:** `TOOL-aSparedStart-3@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the n of a printed bound is done.timeout in seconds, rounded to one decimal
- **After:** renderSeconds cuts that figure down to one decimal, and a bound of whole seconds still prints with none
- **Cause:** builder discovery
- **Reason:** AC1 and AC3 want n under 8, and a hook that starts its child soon after its own start has a bound so near 8 that it rounds up to it; cut down, the line also never names more time than the child had
- **Evidence:** tools/process-monitor/procmon-hook.js#renderSeconds
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSparedStart under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSparedStart-3
- **Made-by:** lease-aSparedStart
- **Origin:** written
