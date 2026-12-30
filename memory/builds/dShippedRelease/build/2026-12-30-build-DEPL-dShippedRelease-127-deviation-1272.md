# DEPL-dShippedRelease-127 deviation 1272 — the lander's run is observed by a probe and has no arm here

**Serves:** deviation DEPL-dShippedRelease-127

- **Departs from:** `DEPL-dShippedRelease-127@rev-6` [6 AC3, 7]
- **Hand-off:** spec-to-code
- **Before:** The one arm, in the emitter, covers AC1, AC2 and AC3.
- **After:** The arm covers AC1 and AC2. AC3 was observed by a scratch clone over a bare scratch remote, once as built and once with `target_context` restored, and the ledger holds both runs.
- **Cause:** builder discovery
- **Reason:** S22 of DEPL-dShippedRelease-144 gives that run its arm beside arm 24 of the lander's own suite, which is slow and is no path of this pass.
- **Evidence:** tools/push-main.sh#write_prepared_merge
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-127
- **Made-by:** lease-dShippedRelease
- **Origin:** written
