# TOOL-dRedeemedHarness-10 deviation 25 — the shell-role rows of the driver and its suite are widened

**Serves:** deviation TOOL-dRedeemedHarness-10

- **Departs from:** `TOOL-dRedeemedHarness-10@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the driver and its suite alone
- **After:** one widen record raises two rows of memory/project/shell-role.txt, the driver's from 13677 to 13681 code lines and the suite's from 19282 to 19294
- **Cause:** builder discovery
- **Reason:** each shell file is held at its recorded count, and S1 and S2 add code lines to both
- **Evidence:** tools/gate-lint/sh_hygiene.py#run_shell_role_scan
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-10
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
