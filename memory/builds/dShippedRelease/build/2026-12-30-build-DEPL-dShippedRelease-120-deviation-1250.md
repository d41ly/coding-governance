# DEPL-dShippedRelease-120 deviation 1250 — the row of exit 3 stood already, so the descriptor is not changed

**Serves:** deviation DEPL-dShippedRelease-120

- **Departs from:** `DEPL-dShippedRelease-120@rev-6` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** This unit writes the row of `code = 3` into `tools/integrations/kit.toml`, its presence and its absence both.
- **After:** The row reads as S1 states it and this pass writes nothing there. What is built is the case of S2.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-74 gave the row its presence, DEPL-dShippedRelease-87 its code and DEPL-dShippedRelease-89 its absence, the last once the emitter told a project's own workflow from one a render left.
- **Evidence:** `tools/integrations/kit.toml#ci-not-declared`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-120
- **Made-by:** lease-dShippedRelease
- **Origin:** written
