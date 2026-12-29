# DEPL-dShippedRelease-99 deviation 1136 — the help page says that such an address is recorded as null

**Serves:** deviation DEPL-dShippedRelease-99

- **Departs from:** `DEPL-dShippedRelease-99@rev-3` [4 Files touched, 5 user docs]
- **Hand-off:** spec-to-code
- **Before:** Three files are touched, and no surface a reader of help/ meets changes.
- **After:** The section of help/upgrade-steps.md on where an install came from says it in one sentence, and memory/map/generated/symbols.json and the generated indexes of the build are rendered again.
- **Cause:** builder discovery
- **Reason:** The page lists what makes the address null and tells its reader what to do, and this state was not in the list.
- **Evidence:** `help/upgrade-steps.md`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-99
- **Made-by:** lease-dShippedRelease
- **Origin:** written
