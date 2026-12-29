# DEPL-dShippedRelease-17 deviation 1167 — a hook of a program's own adopt is named by its verb, and neither an offer nor a rollback writes one

**Serves:** deviation DEPL-dShippedRelease-17

- **Departs from:** `DEPL-dShippedRelease-17@rev-7` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** A row's id is hook/<name>, the name the hook's, and adopt is the hook of both the census and the declarations.
- **After:** The ids are hook/test.seed, hook/adopt.census and hook/adopt.declarations. An apply keeps the rows of the kinds attended and install. An offered update and a rollback write no such row.
- **Cause:** builder discovery
- **Reason:** Under one id the first update would take the place of the install's open census row, which runs once and is named nowhere else. An offer's order gives each hook already, and a rollback moves to a release whose hooks have run.
- **Evidence:** `tools/govkit/kit_walk.py#derive_hook_id`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-17
- **Made-by:** lease-dShippedRelease
- **Origin:** written
