# DEPL-dShippedRelease-9 deviation 1278 — a region row belongs to one renderer, so no other row can leave the claims compare by it

**Serves:** deviation DEPL-dShippedRelease-9

- **Departs from:** `DEPL-dShippedRelease-9@rev-6` [2 S2, 8 F9]
- **Hand-off:** spec-to-code
- **Before:** Any row with a `region` leaves the claims compare.
- **After:** A row of `playbook:runbook` leaves it. A `region` on a row of another renderer is red, and so is a runbook row with none.
- **Cause:** builder discovery
- **Reason:** A `hand` row with a `region` would else claim an instruction file and be graded by nobody.
- **Evidence:** tools/playbook/instruction_units.py#check_renderers
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-9
- **Made-by:** lease-dShippedRelease
- **Origin:** written
