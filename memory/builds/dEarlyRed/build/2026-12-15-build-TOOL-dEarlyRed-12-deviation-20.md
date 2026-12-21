# TOOL-dEarlyRed-12 deviation 20 — the GIT_-free spawn environment both grant-arm git calls share is extracted as buildGrantGitEnv, a function the inventory does not list

**Serves:** deviation TOOL-dEarlyRed-12

- **Departs from:** `TOOL-dEarlyRed-12@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the inventory mints checkSuiteOwned, readGrantAuthority, two constants and write_grant_authority, and checkSuiteOwned drops every GIT_ variable as checkKitTouched drops them
- **After:** a fourth function, buildGrantGitEnv in gate-guard.js, builds that environment once and both checkKitTouched and checkSuiteOwned call it
- **Cause:** builder discovery
- **Reason:** the second instance of one environment build is extracted rather than copied, the charter reuse rule; the lexicon admits the name
- **Evidence:** tools/unattended/gate-guard.js#buildGrantGitEnv
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-12
- **Made-by:** lease-dEarlyRed
