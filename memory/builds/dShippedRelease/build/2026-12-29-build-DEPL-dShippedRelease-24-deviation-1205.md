# DEPL-dShippedRelease-24 deviation 1205 — the wiring check asks for the guards only where a policy kit is installed

**Serves:** deviation DEPL-dShippedRelease-24

- **Departs from:** `DEPL-dShippedRelease-24@rev-6` [2 Scope]
- **Hand-off:** spec-to-code
- **Before:** `check-wiring.sh` calls `--check-guards` once.
- **After:** It calls it where a policy kit resolves, says so in a `note` where the installed settings-merge is older than the verb, and counts an exit above one as `UNWIRED`.
- **Cause:** builder discovery
- **Reason:** With no policy kit the key cannot be set, and every session of such an install would have carried a line saying so.
- **Evidence:** `tools/check-wiring.sh#check_guards`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-24
- **Made-by:** lease-dShippedRelease
- **Origin:** written
