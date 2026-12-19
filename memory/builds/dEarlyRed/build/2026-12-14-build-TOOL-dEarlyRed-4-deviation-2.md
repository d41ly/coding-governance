# TOOL-dEarlyRed-4 deviation 2 — the suite arms grow gate-guard.test.sh past its shell-role row, which the files-touched list omits

**Serves:** deviation TOOL-dEarlyRed-4

- **Departs from:** `TOOL-dEarlyRed-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** files touched lists tools/unattended/gate-guard.test.sh for the two New arm lines and no ledger row for its growth
- **After:** the two arms are built in the suite, which now holds about 699 code lines against its shrink-only shell-role row of 635; the row raise in memory/project/shell-role.txt is outside this pass's write set and is owed at the close
- **Cause:** builder discovery
- **Reason:** sh_hygiene.py --shell-role holds each shell file to its row and any growth reds the bar; S6 puts the arms in this suite, so the raise is needed and only the main loop or the owner may widen the row
- **Evidence:** memory/project/shell-role.txt@1e78076c:133
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dEarlyRed under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyRed-4
- **Made-by:** lease-dEarlyRed
