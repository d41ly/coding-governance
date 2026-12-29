# DEPL-dShippedRelease-28 deviation 1183 — a grant for a role that declares no gates is held

**Serves:** deviation DEPL-dShippedRelease-28

- **Departs from:** `DEPL-dShippedRelease-28@rev-5` [4 The inputs]
- **Hand-off:** spec-to-code
- **Before:** A [gates] row is proposed as a [[role]] patch for the legs that the field of the role lacks.
- **After:** Where the role declares no gates field at all the proposal prints held, and accept is refused.
- **Cause:** builder discovery
- **Reason:** The composition holds out a patch of a field that the row of gov does not have, so the row would land and do nothing, while the house file does grant the leg today.
- **Evidence:** `tools/playbook/adopt_declarations.py#derive_house_proposals`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-28
- **Made-by:** lease-dShippedRelease
- **Origin:** written
