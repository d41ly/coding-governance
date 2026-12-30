# DEPL-dShippedRelease-141 deviation 1353 — the leg row never held a guard, so nothing is edited

**Serves:** deviation DEPL-dShippedRelease-141

- **Departs from:** `DEPL-dShippedRelease-141@rev-3` [2 S1 and 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** The deploy items row loses the guard unit 138 S27 gave it, in the registry and in the rendered manifest.
- **After:** Neither file is changed. The row holds no guard key in tools/govkit/registry.toml, and the render of tools/gate-legs.json moves nothing. The three criteria are proved over the row as it stands.
- **Cause:** builder discovery
- **Reason:** The pass of DEPL-dShippedRelease-138 was told not to give the row the guard its S27 states, since this unit takes it off, so the state S1 asks for already stands.
- **Evidence:** `tools/govkit/registry.toml#exempt_leg`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-141
- **Made-by:** lease-dShippedRelease
- **Origin:** written
