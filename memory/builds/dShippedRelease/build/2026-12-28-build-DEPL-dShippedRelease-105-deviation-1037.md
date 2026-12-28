# DEPL-dShippedRelease-105 deviation 1037 — the red of a promotion is an outcome of its own in the release program

**Serves:** deviation DEPL-dShippedRelease-105

- **Departs from:** `DEPL-dShippedRelease-105@rev-5` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names the engine, its host half, the release program, its cases and the help page, and no file of the loop or the runtime kit.
- **After:** tools/loop/loop.toml gives item.release.promote the outcome red, routed to item.release.route, which may then follow the promote. The contract of point.flow.release in tools/runtime/points.toml states the new exit, the kit README its table, and the shell-role ledger holds the host script at its new count of code lines by a widening record.
- **Cause:** builder discovery
- **Reason:** The walk goes where the definition routes an outcome, so S2's way straight to release.route needs that route: without it the promote would have to answer promoted for a commit that does not run. The contract and the ledger row would else be false.
- **Evidence:** `tools/integrations/release.py#run_release_items`, which follows the row item.release.promote of tools/loop/loop.toml
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-105
- **Made-by:** lease-dShippedRelease
- **Origin:** written
