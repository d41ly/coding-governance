# DEPL-dShippedRelease-77 deviation 979 — the host script's growth widens the shell-role ledger

**Serves:** deviation DEPL-dShippedRelease-77

- **Departs from:** `DEPL-dShippedRelease-77@rev-8` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names no shell-role ledger, and one widening record, for the two policy keys.
- **After:** memory/project/shell-role.txt holds the host script at its new count of code lines, by a second widening record of this unit.
- **Cause:** builder discovery
- **Reason:** The ledger holds each shell file at its count of code lines and only shrinks, so the two reads and the first start of S1 to S6 would red the leg without the row.
- **Evidence:** `tools/gate-lint/sh_hygiene.py#run_shell_role_scan`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-77
- **Made-by:** lease-dShippedRelease
- **Origin:** written
