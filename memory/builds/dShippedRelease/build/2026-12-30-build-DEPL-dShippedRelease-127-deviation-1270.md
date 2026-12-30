# DEPL-dShippedRelease-127 deviation 1270 — the proof stands in the deployer's own matrix, on the clone that was there

**Serves:** deviation DEPL-dShippedRelease-127

- **Departs from:** `DEPL-dShippedRelease-127@rev-6` [2 S1, 4 Files touched, 6 AC1, 7]
- **Hand-off:** spec-to-code
- **Before:** `python ci_emit.py --fixture --case mint-moved-kit` runs on a clone, and S1 and S2 are written in the emitter.
- **After:** `python tools/govkit/matrix.py --case mint-moved-kit` does, on the clone of `build_mint_clone`, which DEPL-dShippedRelease-122 built. What this unit adds is in `tools/govkit/matrix.py` alone, and the emitter is not changed. A row of the case holds that the clone's `deploy.toml` is the blob gov tracks.
- **Cause:** builder discovery
- **Reason:** The emitter ships and an adopter has no `mint`. DEPL-dShippedRelease-140 gives every such case this home, so it is written there once.
- **Evidence:** tools/govkit/matrix.py#check_moved_kit
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-127
- **Made-by:** lease-dShippedRelease
- **Origin:** written
