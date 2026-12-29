# DEPL-dShippedRelease-74 deviation 1220 — the lost render that is planted is the emitter's refusal, and an exit of 0 with no file is still accepted

**Serves:** deviation DEPL-dShippedRelease-74

- **Departs from:** `DEPL-dShippedRelease-74@rev-7` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** An absent render of an opting project fails `apply`, since the probe does not match, and the arm fails where the outcome row is taken out.
- **After:** A project that opted in and whose render refuses fails by the path. An emitter that exits 0 and writes nothing reads `ci-not-declared`, and the case says so. The arm for it fails where a row accepts the refusal.
- **Cause:** builder discovery
- **Reason:** No probe of a descriptor reads the table, so the row cannot tell the two exits of 0 apart. An exit of the stop's own is the scope of DEPL-dShippedRelease-87, and until DEPL-dShippedRelease-122 lands the minter reads one as a failed regenerate.
- **Evidence:** `tools/govkit/govkit.py#classify_outcome`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-74
- **Made-by:** lease-dShippedRelease
- **Origin:** written
