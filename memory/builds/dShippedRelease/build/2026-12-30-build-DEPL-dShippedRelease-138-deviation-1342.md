# DEPL-dShippedRelease-138 deviation 1342 — the leg deploy items keeps no guard

**Serves:** deviation DEPL-dShippedRelease-138

- **Departs from:** `DEPL-dShippedRelease-138@rev-12` [2 S27, 6 AC15 and 8 F4]
- **Hand-off:** spec-to-code
- **Before:** The row of the leg holds a guard of five paths, and AC15 reads them in tools/gate-legs.json.
- **After:** The row holds no guard, as at the base, and neither tools/govkit/registry.toml nor tools/gate-legs.json is written. AC15 is answered with what the row reads: it has no guard, so an edit of tools/workflows/review_replay.py selects the leg, as every edit does.
- **Cause:** builder discovery
- **Reason:** SUPERSEDED by DEPL-dShippedRelease-141, which takes the guard off and restates AC15. A guard written here would stand for one commit, and its paths leave out the driver and the lander that the cases run.
- **Evidence:** `tools/govkit/registry.toml#deploy items`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-138
- **Made-by:** lease-dShippedRelease
- **Origin:** written
