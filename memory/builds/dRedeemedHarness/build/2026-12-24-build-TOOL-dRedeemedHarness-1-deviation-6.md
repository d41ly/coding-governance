# TOOL-dRedeemedHarness-1 deviation 6 — the shell-role rows of the changed suites are left to the main loop

**Serves:** deviation TOOL-dRedeemedHarness-1

- **Departs from:** `TOOL-dRedeemedHarness-1@rev-1` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files touched name no ledger
- **After:** memory/project/shell-role.txt is not written: the new file has no row and the rows of the changed shell files are stale
- **Cause:** builder discovery
- **Reason:** the ledger holds each shell file at its line count; the dispatch that would have declared it was refused at check 49 on the guards lines of units 2 and 6, and a refusal is binding
- **Evidence:** memory/project/shell-role.txt
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-1
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
