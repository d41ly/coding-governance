# DEPL-dShippedRelease-138 deviation 1344 — a hand-over over a bound of a dash is judged by the lease

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S5 and 8 F2]
- **Hand-off:** spec-to-code
- **Before:** A record-epoch of a dash with a handover-epoch that is not one reads forged, whatever the lease says.
- **After:** A bound of a dash compares nothing, and the lease and its history decide. With no lease on the remote, the world of the case, that is forged as the spec asks.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-123, deviation 957. A hand-over that the history of the lease bears out is not forged by a bound that says nothing.
- **Evidence:** `tools/loop/deploy_items.py#check_handed_over`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
