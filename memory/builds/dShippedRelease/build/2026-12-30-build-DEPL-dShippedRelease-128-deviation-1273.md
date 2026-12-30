# DEPL-dShippedRelease-128 deviation 1273 — the two landing cases and the token walk's arm stand in the deployer's own matrix, over one clone a run

**Serves:** deviation DEPL-dShippedRelease-128

- **Departs from:** `DEPL-dShippedRelease-128@rev-7` [2 S1, 2 S2, 4 Files touched, 6 AC1, 6 AC2, 7]
- **Hand-off:** spec-to-code
- **Before:** `python ci_emit.py --fixture --case mint-regenerate-kits` and `--case mint-no-outcome-kit` run in the emitter, and only S3 is in `tools/govkit/matrix.py`.
- **After:** `python tools/govkit/matrix.py --case <name>` runs both, and `mint-descriptors`, the arm of S3 with its two plants. Every case that mints gets one clone from `build_mint_clone`, put back to its first commit between cases. The clone leaves `.process-monitor.conf` out of its work tree, and its remote takes no push. The emitter is not changed.
- **Cause:** builder discovery
- **Reason:** The emitter ships and an adopter has no `mint`. DEPL-dShippedRelease-140 gives every such case this home, so it is written there once. The clone could be built only once in a run, which held while one case used it.
- **Evidence:** tools/govkit/matrix.py#MINT_CASES
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-128
- **Made-by:** lease-dShippedRelease
- **Origin:** written
