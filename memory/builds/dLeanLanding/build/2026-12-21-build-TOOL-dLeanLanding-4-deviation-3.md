# TOOL-dLeanLanding-4 deviation 3 — a met close under a prompt-mode spec-audit admission prints its admission line twice

**Serves:** deviation TOOL-dLeanLanding-4

- **Departs from:** `TOOL-dLeanLanding-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The early pass prints nothing for a met item, so a close whose items are all met prints what it prints today.
- **After:** Built as designed; check_authorization echoes `unattended: spec-audit — admitted under prompt mode ...` on stdout outside DOD_OUT, so under a prompt-mode README whose spec-audit opt-in is admitted that line prints once per pass, twice on a met close; every other met close prints what it printed at the base.
- **Cause:** builder discovery
- **Reason:** The line is printed by a helper of authorization-reachable, not through DOD_OUT, so the pass argument cannot silence it without a stdout capture the design does not have; it is report-only and moves no verdict and no exit.
- **Evidence:** `tools/unattended/unattended.sh#check_authorization`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-4
- **Made-by:** lease-dLeanLanding
- **Origin:** written
