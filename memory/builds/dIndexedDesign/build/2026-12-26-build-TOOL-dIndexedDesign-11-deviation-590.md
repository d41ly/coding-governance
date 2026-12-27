# TOOL-dIndexedDesign-11 deviation 590 — the set check's row declares a ceiling

**Serves:** deviation TOOL-dIndexedDesign-11

- **Departs from:** `TOOL-dIndexedDesign-11@rev-5` [§2 S4]
- **Hand-off:** spec-to-code
- **Before:** the row gains red_after_land and pack by hand, and its gov block carries a chunk alone
- **After:** the gov block also carries an empty guard and a ceiling, the ceiling sized past the leg's recorded reading by the declared margin
- **Cause:** builder discovery
- **Reason:** Every other row of the manifest declares a ceiling, and a leg with none is unbounded on the bar and has nothing its evidence row can be held against
- **Evidence:** tools/unattended/kit.toml#leg.unattended.playbook-set-check
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-11
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
