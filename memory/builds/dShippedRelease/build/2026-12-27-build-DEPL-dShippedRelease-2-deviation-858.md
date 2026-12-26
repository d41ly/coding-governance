# DEPL-dShippedRelease-2 deviation 858 — the loop kit derives the distill line and the driver writes it, through a verb the inventory lacks

**Serves:** deviation DEPL-dShippedRelease-2

- **Departs from:** `DEPL-dShippedRelease-2@rev-4` [4, Inventory]
- **Hand-off:** spec-to-code
- **Before:** S1 has `run_deploy_distill` set the record's field through `set_landing_field`, and the inventory names no verb for the driver's call.
- **After:** `run_deploy_distill` prints the line behind the verb `landing-distill`, and the driver's `write_landing_distill` sets the field with `set_landing_field`, reads it back with `check-distill` and prints the line. The verb refuses a landing of another build and writes nothing there. `test_distill_armed`, `print_distill_check` and `print_landing_state` are the other names it adds.
- **Cause:** builder discovery
- **Reason:** `set_landing_field` is the driver's shell function, and the record door of this kit renders text and never writes the ref, as `landing-body` and `landing-change` do.
- **Evidence:** `tools/unattended/unattended.sh#write_landing_distill`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-2
- **Made-by:** lease-dShippedRelease
- **Origin:** written
