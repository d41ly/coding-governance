# DEPL-dShippedRelease-145 deviation 1284 — the clone, the context ahead of the loop and both cases stood, so the engine is not changed

**Serves:** deviation DEPL-dShippedRelease-145

- **Departs from:** `DEPL-dShippedRelease-145@rev-4` [1, 2 S1, 2 S2, 2 S4, 4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** `build_mint_clone` is a plain `git clone` whose identity is set after it, S2 changes `tools/govkit/govkit.py`, and at the spec's base the arm omits `mint-no-outcome-kit`.
- **After:** DEPL-dShippedRelease-122 and DEPL-dShippedRelease-128 built all of it. The clone borrows its objects by `--shared`, sets its config as it is made, leaves the build records and `.process-monitor.conf` out of its work tree and takes no push. This pass adds the name of each path it copied to its line, and does not touch the engine.
- **Cause:** builder discovery
- **Reason:** Those units were told to write the last shape at once. Borrowed objects reach across volumes too, and a clone that holds that conf would start a watcher.
- **Evidence:** tools/govkit/matrix.py#build_mint_clone
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-145
- **Made-by:** lease-dShippedRelease
- **Origin:** written
