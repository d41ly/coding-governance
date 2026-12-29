# DEPL-dShippedRelease-8 deviation 1209 — two outcome rows accept a render that was not asked for

**Serves:** deviation DEPL-dShippedRelease-8

- **Departs from:** `DEPL-dShippedRelease-8@rev-8` [2 S6]
- **Hand-off:** spec-to-code
- **Before:** S6 adds a rendered row, an adopter argv and a regenerate row, and no outcome row.
- **After:** The descriptor holds two `[[outcome]]` rows for exit 0, one for a project with no workflow and one for a project with it, and its `[check]` reason says what is true now.
- **Cause:** builder discovery
- **Reason:** With no such row an install that asks for no workflow fails, since a rendered file is absent. One row alone would refuse the update of a project that has the file.
- **Evidence:** `tools/govkit/govkit.py#outcome_accepted`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-8
- **Made-by:** lease-dShippedRelease
- **Origin:** written
