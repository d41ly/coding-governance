# TOOL-dRedeemedHarness-8 deviation 19 — the shell-role row is widened, eleven block headers are split, and one binding line leaves

**Serves:** deviation TOOL-dRedeemedHarness-8

- **Departs from:** `TOOL-dRedeemedHarness-8@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the driver suite alone, and says nothing of its comment blocks or of the binding TOOL-dRedeemedHarness-2 wrote by hand
- **After:** one widen record raises the row of the suite in memory/project/shell-role.txt from 18792 to 18828 code lines, eleven headers the rename touches are blocks of at most 12 lines (PINNED at cd25cd6411) with their words kept, and the hand-written binding of session `d6` is gone
- **Cause:** builder discovery
- **Reason:** each shell file is held at its recorded count and the suite already stood 32 over its row at the base; a comment block a change touches may hold 12 lines (PINNED at cd25cd6411); and `run_deadline_arm` now binds `d6` itself
- **Evidence:** tools/gate-lint/sh_hygiene.py#run_shell_role_scan
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dRedeemedHarness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dRedeemedHarness-8
- **Made-by:** lease-dRedeemedHarness
- **Origin:** written
