# DEPL-dShippedRelease-122 deviation 1258 — a remote's name in the fixture of the imported CI jobs is the fixture's own

**Serves:** deviation DEPL-dShippedRelease-122

- **Departs from:** `DEPL-dShippedRelease-122@rev-9` [4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The files are the engine, its suite and the emitter.
- **After:** `tools/integrations/ci_import.py` is changed as well: its scratch project calls its one remote by the constant `FX_HUB`, where two lines spelled the common name. The emitter is not changed at all.
- **Cause:** builder discovery
- **Reason:** The brief of this pass asks for the repair of a red that DEPL-dShippedRelease-19 left in the check on remote literals.
- **Evidence:** tools/integrations/ci_import.py#FX_HUB
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-122
- **Made-by:** lease-dShippedRelease
- **Origin:** written
