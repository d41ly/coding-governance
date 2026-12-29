# DEPL-dShippedRelease-62 deviation 1109 — apply asks ahead of the write lock, not beside validate_gate_runner

**Serves:** deviation DEPL-dShippedRelease-62

- **Departs from:** `DEPL-dShippedRelease-62@rev-5` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The check runs in the pre-write containment pass of apply, beside validate_gate_runner, and the release of the lock cleans up after it.
- **After:** It stays where DEPL-dShippedRelease-25 put it, ahead of demand_writable_target, and update asks at the same place on its own road.
- **Cause:** builder discovery
- **Reason:** Taking the lock makes .governance/outbox/, which its release leaves behind. The case refused-clean, run over the place the spec names, reads that directory left in the target, and S1 asks for a place ahead of any write.
- **Evidence:** `tools/govkit/govkit.py#_cmd_apply`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-62
- **Made-by:** lease-dShippedRelease
- **Origin:** written
