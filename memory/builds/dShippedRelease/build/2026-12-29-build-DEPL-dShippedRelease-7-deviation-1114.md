# DEPL-dShippedRelease-7 deviation 1114 — a shallow clone reads unverified, and gov counts by ancestry

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [8 Open questions F5]
- **Hand-off:** spec-to-code
- **Before:** Under any-commit the count is the tags dated after the commit that last changed the receipt, in both programs.
- **After:** The install's count is that one, read in UTC, and unverified where the clone is shallow and that commit is its cut. Gov, which holds the history, counts the releases that the receipt's gov_commit does not hold.
- **Cause:** builder discovery
- **Reason:** The oldest commit of a shallow clone seems to write every file, so its date would hide releases and read level. Gov needs no date.
- **Evidence:** `tools/run-gates/check_currency.py#read_install_day`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
