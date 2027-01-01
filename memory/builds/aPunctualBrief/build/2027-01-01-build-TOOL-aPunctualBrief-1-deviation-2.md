# TOOL-aPunctualBrief-1 deviation 2 — only a line the reader wrote refuses a commit

**Serves:** deviation TOOL-aPunctualBrief-1

- **Departs from:** `TOOL-aPunctualBrief-1@rev-1` [4]
- **Hand-off:** spec-to-code
- **Before:** exit 1 of the module sets the refusal, and any other exit prints that the check did not run
- **After:** the driver matches the exit together with the line brief-row: unusable, so an exit 1 with any other text is said and let through
- **Cause:** builder discovery
- **Reason:** python exits 1 on a traceback too, as on a broken install whose history_store.py is missing, and S5 lets a commit through where the module cannot answer
- **Evidence:** tools/unattended/unattended.sh#check_commit_message
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aPunctualBrief under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aPunctualBrief-1
- **Made-by:** lease-aPunctualBrief
- **Origin:** written
