# DEPL-dShippedRelease-9 deviation 1281 — the pin's other arm is gone, since nothing can stand under zero

**Serves:** deviation DEPL-dShippedRelease-9

- **Departs from:** `DEPL-dShippedRelease-9@rev-6` [2 S6, 6 AC6]
- **Hand-off:** spec-to-code
- **Before:** `PROBLEM_PIN` moves to 0 and the ratchet around it is not named.
- **After:** The arm that asked for a lower pin is deleted with the history of its values, and the remedy of a problem is a render of the order.
- **Cause:** builder discovery
- **Reason:** A count is never less than 0, so the arm was dead at this pin.
- **Evidence:** tools/govkit/check_runbook_parity.py#main
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-9
- **Made-by:** lease-dShippedRelease
- **Origin:** written
