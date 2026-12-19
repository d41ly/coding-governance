# TOOL-dEarlyRed-4 deviation 3 — a granted name must hold no whitespace, a check the five steps do not list

**Serves:** deviation TOOL-dEarlyRed-4

- **Departs from:** `TOOL-dEarlyRed-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** a suite that passes the five steps gets a grant line naming its basename
- **After:** a basename holding whitespace is skipped as well, so no tab or newline in a file name can add a field or a line to the grant file
- **Cause:** builder discovery
- **Reason:** the block splits a grant line at tabs and its names at spaces, so a file name with a tab or newline would forge a field or a whole grant line; section 5 prices only the session id as shape-checked
- **Evidence:** tools/unattended/gate-guard.js#writeTouchedSuiteGrants
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-4
- **Made-by:** lease-dEarlyRed
