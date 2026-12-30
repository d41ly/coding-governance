# TOOL-aForeignRunner-3 deviation 2 — a README whose opened value ends in a CR keeps the reader it had

**Serves:** deviation TOOL-aForeignRunner-3

- **Departs from:** `TOOL-aForeignRunner-3@rev-1` [4]
- **Hand-off:** spec-to-code
- **Before:** §4 says a trailing CR stays in the opened value, so a CRLF README is skipped as it is today
- **After:** the leg reads opened in bash and hands a value ending in a CR to the sed and head pipeline it replaced
- **Cause:** builder discovery
- **Reason:** on Windows, where every runner and node runs this leg, sed drops that CR and the README is graded today; keeping the CR would have skipped it, and §3 lets no outcome change
- **Evidence:** tools/unattended/check-brief-recorded.sh#opened
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aForeignRunner under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aForeignRunner-3
- **Made-by:** lease-aForeignRunner
- **Origin:** written
