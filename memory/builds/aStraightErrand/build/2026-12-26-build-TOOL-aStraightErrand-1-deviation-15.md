# TOOL-aStraightErrand-1 deviation 15 — the arms cover what section 7 books, over two fixtures

**Serves:** deviation TOOL-aStraightErrand-1

- **Departs from:** TOOL-aStraightErrand-1@rev-2 [7. Gates]
- **Hand-off:** spec-to-code
- **Before:** one arm of render_agents.py over one fixture repository covers AC1 to AC6, AC7 has no arm, and check_closing_command returns R19's defects alone
- **After:** check_close_pass_arm covers AC1 to AC6 less the widened row of AC1 and the refused text of AC3, which check_close_kits_arm covers over the real kits, or skips with a printed line; arm 78 of adopt-roles.test.sh covers AC7 and runs the checker itself; and check_closing_command also returns how many roles it graded, which the summary prints
- **Cause:** review finding
- **Reason:** review findings M6 to M9: the first fixture held no shell-role population and no playbook kit, so those cases never ran, and R19 could be unwired or grade nothing unseen
- **Evidence:** tools/roles/render_agents.py check_close_kits_arm; arm 78 of tools/roles/adopt-roles.test.sh
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-1
- **Made-by:** lease-aStraightErrand
- **Origin:** written
