# DEPL-dShippedRelease-98 deviation 1142 — the upgrade page says which addresses are refused and which are recorded as null

**Serves:** deviation DEPL-dShippedRelease-98

- **Departs from:** `DEPL-dShippedRelease-98@rev-3` [5 user docs]
- **Hand-off:** spec-to-code
- **Before:** No surface a reader of help/ meets changes.
- **After:** help/upgrade-steps.md says that an update step is refused over a password in the scp form or with a raw slash in it, what is not seen, and that such an address of gov is recorded as null. The symbol map and the build's generated indexes are rendered again.
- **Cause:** builder discovery
- **Reason:** A step that ran before may now be refused, and the page lists what refuses one.
- **Evidence:** `help/upgrade-steps.md`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-98
- **Made-by:** lease-dShippedRelease
- **Origin:** written
