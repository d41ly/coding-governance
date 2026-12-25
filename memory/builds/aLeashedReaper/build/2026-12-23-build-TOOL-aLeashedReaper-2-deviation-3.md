# TOOL-aLeashedReaper-2 deviation 3 — two older assertions of arm 14h2 read the whole output, which now holds the NOTE

**Serves:** deviation TOOL-aLeashedReaper-2

- **Departs from:** TOOL-aLeashedReaper-2@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the suite gains new arms in its shell-scan section, and no older arm is named as moving
- **After:** two TOOL-dEarlyRed arms beside them are narrowed: the one that wants no line naming fx/gone.sh now looks at FINDING lines, since the NOTE quotes that row as its first finding, and the one that wants no widen text after a shrink stops at the NOTE
- **Cause:** builder discovery
- **Reason:** S3 prints what the older assertion held must be absent from the whole output
- **Evidence:** tools/run-gates/run-gates.test.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aLeashedReaper under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLeashedReaper-2
- **Made-by:** owner
- **Origin:** written
