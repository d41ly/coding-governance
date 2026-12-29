# DEPL-dShippedRelease-20 deviation 1156 — an order's shape has no closing sentence, and its reason says what comes next

**Serves:** deviation DEPL-dShippedRelease-20

- **Departs from:** `DEPL-dShippedRelease-20@rev-4` [4 Design The order]
- **Hand-off:** spec-to-code
- **Before:** Every order ends with: The next update --write reads the witness and records this done.
- **After:** render_attended_order ends at the command, and what the next run does is part of why. A step's up keeps the sentence it had. A step's down says that the next rollback stops here again where the receipt records the step.
- **Cause:** builder discovery
- **Reason:** The sentence is true of a step's up alone. No run reads a witness for a hook, a retrust or a down, and the landed text told a down the same.
- **Evidence:** `tools/govkit/upgrade_steps.py#write_attended_order`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-20
- **Made-by:** lease-dShippedRelease
- **Origin:** written
