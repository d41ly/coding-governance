# DEPL-dShippedRelease-138 deviation 1351 — the act lease released takes an epoch and names a landing

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S44 and 6 AC31]
- **Hand-off:** spec-to-code
- **Before:** The act takes a flag from with an epoch and prints the newest released epoch at or above it.
- **After:** It takes an epoch and names the landing that was handed over at it, exit 0, 1 where none was and 2 where the history does not read. The rows DSR123 S4 of the suite hold each exit by its whole line, so no row is added.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-123, deviation 956. An epoch alone does not say which landing was handed over.
- **Evidence:** `tools/unattended/unattended.sh#print_lease_released`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
