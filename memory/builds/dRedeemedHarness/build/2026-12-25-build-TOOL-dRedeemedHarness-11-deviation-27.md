# TOOL-dRedeemedHarness-11 deviation 27 — the shell-role row of the driver suite is widened by two code lines

**Serves:** deviation TOOL-dRedeemedHarness-11

- **Departs from:** `TOOL-dRedeemedHarness-11@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the driver and its suite alone
- **After:** one widen record raises the row of the suite in memory/project/shell-role.txt from 19294 to 19296 code lines
- **Cause:** builder discovery
- **Reason:** each shell file is held at its recorded count, and S1, S3 and S5 add two code lines net to the suite
- **Evidence:** tools/gate-lint/sh_hygiene.py#run_shell_role_scan
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-11
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
