# DEPL-dShippedRelease-24 deviation 1203 — the managed guards run ahead of the project's packs

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-6` [2 Scope]
- **Hand-off:** spec-to-code
- **Before:** A managed row replaces the project's row of its name, and is added where that table lacks it.
- **After:** It does, and the managed rows run first, in the order of their own table.
- **Cause:** builder discovery
- **Reason:** In the project's place a row of the project's could run before a guard, and one with a value the runner cannot take ended the dispatcher before the guard ran.
- **Evidence:** `tools/runtime/dispatch.js#readManagedRows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
