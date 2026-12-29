# DEPL-dShippedRelease-7 deviation 1116 — gov's own row of the leg runs the planted cases, and a refused policy read is red

**Serves:** deviation DEPL-dShippedRelease-7

- **Departs from:** `DEPL-dShippedRelease-7@rev-5` [2 Scope S5]
- **Hand-off:** spec-to-code
- **Before:** The leg runs check_currency.py --leg, and prints not armed for every value but red.
- **After:** An adopter's row runs --leg and gov's row runs --selftest, by its gov sub-table. The leg reds where currency.on-behind does not read, and grades the count against the bound as it is now.
- **Cause:** builder discovery
- **Reason:** Gov's own count is always none, so --leg there would grade nothing, and a gate whose arming does not read has not passed.
- **Evidence:** `tools/run-gates/kit.toml#leg.run-gates.currency-releases-behind-gov`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-7
- **Made-by:** lease-dShippedRelease
- **Origin:** written
