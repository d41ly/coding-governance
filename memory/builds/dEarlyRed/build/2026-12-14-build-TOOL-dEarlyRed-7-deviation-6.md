# TOOL-dEarlyRed-7 deviation 6 — the suite arm grows unattended.test.sh past its shell-role row, which the files-touched list does not name

**Serves:** deviation TOOL-dEarlyRed-7

- **Departs from:** `TOOL-dEarlyRed-7@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names tools/unattended/unattended.test.sh and no shell-role ledger row, though S6 adds an arm to that suite
- **After:** the arm adds 6 code lines, so unattended.test.sh measures 17899 against its shell-role row of 17893; the row and its widen record are owed by the main loop, outside this pass's declared write set
- **Cause:** builder discovery
- **Reason:** the suite sat exactly at its row (17893 code lines measured at the dispatch commit), so any arm S6 requires grows it; the shell-role leg reds a file above its row until the row is widened through the ledger's widen route, as unit 4's gate-guard.test.sh growth was
- **Evidence:** memory/project/shell-role.txt@88b02953:144
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-7
- **Made-by:** lease-dEarlyRed
