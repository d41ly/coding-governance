# TOOL-aPunctualBrief-3 deviation 8 — the general repair stages the brief too

**Serves:** deviation TOOL-aPunctualBrief-3

- **Departs from:** `TOOL-aPunctualBrief-1@rev-2` [4]
- **Hand-off:** spec-to-code
- **Before:** for any word but left-out the repair is --brief, then stage the run record, then commit again
- **After:** the repair is --brief, then stage the run record and the brief, then commit again without naming paths; and the check decides on the reader's stdout alone, its stderr read only for the line that says it did not run
- **Cause:** builder discovery
- **Reason:** findings M5 and M1 of the closing review: a brief recorded and left unstaged met the same refusal again after the printed commands, and a line on stderr turned a refusal into an admission
- **Evidence:** tools/unattended/unattended.sh#check_commit_message
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-3
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
