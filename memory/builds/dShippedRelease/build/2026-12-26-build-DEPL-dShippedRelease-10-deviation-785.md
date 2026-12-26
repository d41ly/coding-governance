# DEPL-dShippedRelease-10 deviation 785 — the wiring leg keeps the unattended Skill's commit-time check

**Serves:** deviation DEPL-dShippedRelease-10

- **Departs from:** `DEPL-dShippedRelease-10@rev-8` [S10]
- **Hand-off:** spec-to-code
- **Before:** S10 retires `unattended skill wiring` and names no commit-time form for the leg that replaces it.
- **After:** the new leg declares `precommit`, `kit_wiring.py --kits unattended`, and the stage `step.build` the retired row carried, and the verb takes a `--kits` list.
- **Cause:** builder discovery
- **Reason:** the retired row was the pre-commit hook's own check of the rendered unattended Skill, and dropping the key would have let a stale render through every commit until the bar.
- **Evidence:** `tools/run-gates/kit_wiring.py#main`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-10
- **Made-by:** lease-dShippedRelease
- **Origin:** written
