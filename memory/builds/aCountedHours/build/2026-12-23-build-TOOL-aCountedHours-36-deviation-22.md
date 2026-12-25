# TOOL-aCountedHours-36 deviation 22 — the suite's arm doubles check_pass_open, not pass_commit

**Serves:** deviation TOOL-aCountedHours-36

- **Departs from:** TOOL-aCountedHours-36@rev-1 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** the arm of AC2 replaces pass_commit with a function that logs its arguments
- **After:** the arm replaces check_pass_open, the reader's only way to pass_commit, and the pass's own probe replaced pass_commit as AC2 says
- **Cause:** builder discovery
- **Reason:** a pass_commit definition in the suite is a new name whose first word the lexicon does not declare, and the staged naming gate refused it
- **Evidence:** tools/unattended/unattended.test.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-36
- **Made-by:** lease-aCountedHours
- **Origin:** written
