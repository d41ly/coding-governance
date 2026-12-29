# DEPL-dShippedRelease-122 deviation 1255 — the case of a moved kit lives in the deployer's own matrix, on one clone builder, and the shipped emitter holds none

**Serves:** deviation DEPL-dShippedRelease-122

- **Departs from:** `DEPL-dShippedRelease-122@rev-9` [6 AC1]
- **Hand-off:** spec-to-code
- **Before:** `python ci_emit.py --fixture --case mint-moved-kit` edits the kit in a scratch clone.
- **After:** `python tools/govkit/matrix.py --case mint-moved-kit` does, through `MINT_CASES` and the door `--case`, over `build_mint_clone`. This serves S1, S2 and S4 of DEPL-dShippedRelease-140 and S1 of DEPL-dShippedRelease-145. The clone borrows its objects and leaves the build records out of its work tree.
- **Cause:** builder discovery
- **Reason:** The emitter ships and an adopter has no `mint`, so the case would red a bar that is not gov's. The later units move it here and give the clone one builder, so it is written once. Without the build records the case is several times quicker, and a mint of every regenerate kit went through on that clone.
- **Evidence:** tools/govkit/matrix.py#build_mint_clone
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-122
- **Made-by:** lease-dShippedRelease
- **Origin:** written
