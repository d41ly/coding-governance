# DEPL-dShippedRelease-17 deviation 1170 — a rollback goes past a down that a person ran, and past a step nobody did

**Serves:** deviation DEPL-dShippedRelease-17

- **Departs from:** `DEPL-dShippedRelease-17@rev-7` [3 Non-goals]
- **Hand-off:** spec-to-code
- **Before:** The reverse walk's own moves belong to TOOL-dSafePassage-4, and it asks a step's check only where no record of the step stands.
- **After:** A down held for a person is recorded as down held. The next rollback asks the step's reverted check, or its witness, records the step rolled back where that says so, and stops there again where it does not. attend runs such a down, and records one that declares down-exit, which no check can judge. A step the forward walk stopped at with no image is asked as one with no record.
- **Cause:** builder discovery
- **Reason:** The brief hands this unit the ask DEPL-dShippedRelease-173. Since S6 every tree on shards stops at an attended step, so a rollback of that update would else ask for a down whose up never ran.
- **Evidence:** `tools/govkit/upgrade_steps.py#derive_undone_phase`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-17
- **Made-by:** lease-dShippedRelease
- **Origin:** written
