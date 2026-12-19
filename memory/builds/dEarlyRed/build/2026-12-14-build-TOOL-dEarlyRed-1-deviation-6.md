# TOOL-dEarlyRed-1 deviation 6 — a pass touching only a suite runs the spawn-idiom row once more over the bar's population, since its suites ride only behind a product source

**Serves:** deviation TOOL-dEarlyRed-1

- **Departs from:** `TOOL-dEarlyRed-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** step 5 reads a scanner exit 2 carrying graded NOTHING as no shell source among the touched paths, a NOTE
- **After:** when the spawn-idiom row grades NOTHING and a touched path ends .test.sh, run_scan runs that row once more with no appended path and keeps only the findings on touched files
- **Cause:** builder discovery
- **Reason:** the spawn scan adds the tracked suites only when the product population is non-empty and the row excludes *.test.sh, so a pass growing only a suite's spawn counts, dFreeFlow's case, would read as a NOTE; the extra run costs about five seconds
- **Evidence:** tools/gate-lint/sh_hygiene.py@fadd0860:1114
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-1
- **Made-by:** lease-dEarlyRed
