# TOOL-dRedeemedHarness-9 deviation 24 — the shell-role row is widened by two code lines

**Serves:** deviation TOOL-dRedeemedHarness-9

- **Departs from:** `TOOL-dRedeemedHarness-9@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the driver suite alone
- **After:** one widen record raises the row of the suite in memory/project/shell-role.txt from 19280 to 19282 code lines
- **Cause:** builder discovery
- **Reason:** each shell file is held at its recorded count, and the new function takes three lines where one continuation line left
- **Evidence:** tools/gate-lint/sh_hygiene.py#run_shell_role_scan
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-9
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
