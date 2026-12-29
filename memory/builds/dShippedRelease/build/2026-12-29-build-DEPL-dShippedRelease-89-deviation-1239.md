# DEPL-dShippedRelease-89 deviation 1239 — the stale line says who wrote the file and which act fits which wish

**Serves:** deviation DEPL-dShippedRelease-89

- **Departs from:** `DEPL-dShippedRelease-89@rev-6` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The line reads `ci emit — not declared · gov-bar.yml stale`.
- **After:** It goes on: a render wrote the file, no table asks for it now, delete it if you want no workflow, or put the table back if you want one.
- **Cause:** builder discovery
- **Reason:** A failure names its own remedy. The emitter cannot know which of the two the project meant, and the receipt does not say either.
- **Evidence:** `tools/integrations/ci/ci_emit.py#STALE`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-89
- **Made-by:** lease-dShippedRelease
- **Origin:** written
