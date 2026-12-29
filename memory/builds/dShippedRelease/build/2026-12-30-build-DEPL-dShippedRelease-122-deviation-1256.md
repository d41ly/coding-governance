# DEPL-dShippedRelease-122 deviation 1256 — the lander's run is observed by a probe and has no arm of its own here

**Serves:** deviation DEPL-dShippedRelease-122

- **Departs from:** `DEPL-dShippedRelease-122@rev-9` [7]
- **Hand-off:** spec-to-code
- **Before:** The arm in the emitter covers AC1 and AC3.
- **After:** No arm covers AC3. It was observed once by a scratch clone, a bare scratch remote and `--prepare`, and the ledger holds the run.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-144 S22 gives that run its arm beside arm 24 of the lander's own suite, which is slow and is no path of this pass.
- **Evidence:** tools/push-main.sh#write_prepared_merge
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-122
- **Made-by:** lease-dShippedRelease
- **Origin:** written
