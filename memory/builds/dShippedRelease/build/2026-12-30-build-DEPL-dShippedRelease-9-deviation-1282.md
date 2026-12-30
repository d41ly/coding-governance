# DEPL-dShippedRelease-9 deviation 1282 — the leg that runs the seven plants is not in the spec's list

**Serves:** deviation DEPL-dShippedRelease-9

- **Departs from:** `DEPL-dShippedRelease-9@rev-6` [7]
- **Hand-off:** spec-to-code
- **Before:** The new arm of `tools/playbook/instruction_units.py` runs under a leg the list names.
- **After:** It runs under `instruction units selftest`, which declares no guard and so runs on every bar. The list does not name it.
- **Cause:** builder discovery
- **Reason:** The list was made from the guards the changed files trip, and that leg has none.
- **Evidence:** tools/gate-legs.json#leg.gov.instruction-units-selftest
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-9
- **Made-by:** lease-dShippedRelease
- **Origin:** written
