# DEPL-dShippedRelease-28 deviation 1180 — one accept writes several rows together through write_overlay_rows

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [2 S4]
- **Hand-off:** spec-to-code
- **Before:** write_overlay_row writes one row of one kind.
- **After:** write_overlay_rows writes the rows of one proposal together, and write_overlay_row calls it with one.
- **Cause:** builder discovery
- **Reason:** A role comes with its workflow entries under one key, and one of them alone in the overlay is the half state the criterion forbids.
- **Evidence:** `tools/playbook/adopt_declarations.py#write_overlay_rows`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
