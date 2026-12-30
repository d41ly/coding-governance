# DEPL-dShippedRelease-106 deviation 1321 — one kit has defaults of its own, and the wording of its line stays

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S60, 6 AC32]
- **Hand-off:** spec-to-code
- **Before:** The integrations kit and the run-gates kit each answer a missing policy kit by a table, on a line opening `policy — no policy kit`.
- **After:** `check_currency.py` does, once a process for each key, on its own line `currency — <key> reads its default`, and a key outside its table raises. The integrations kit refuses without the loop kit, by deviations 1229 and 1290, so `release_fixture.py` has no such case. `currency.max-age-days` is a key and takes the place of a constant.
- **Cause:** builder discovery
- **Reason:** A second reader of the policy in the integrations kit was decided against twice.
- **Evidence:** `tools/run-gates/check_currency.py#resolve_key`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
