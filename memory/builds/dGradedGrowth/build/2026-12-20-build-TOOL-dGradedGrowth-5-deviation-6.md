# TOOL-dGradedGrowth-5 deviation 6 — the pass files four asks and not two

**Serves:** deviation TOOL-dGradedGrowth-5

- **Departs from:** `TOOL-dGradedGrowth-5@rev-1` [§2 S7, §4 The asks]
- **Hand-off:** spec-to-code
- **Before:** two asks, the owed one and the close-gate one, both MED
- **After:** those two and two more at LOW: `TOOL-dGradedGrowth-8`, the loop position that never reads a merged pass branch as built, and `TOOL-dGradedGrowth-9`, the five readers that split with `splitlines`
- **Cause:** builder discovery
- **Reason:** the main loop asked this pass for both, the second owed by the spec of unit 3
- **Evidence:** `tools/loop/position.py#derive_position_into`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dGradedGrowth under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dGradedGrowth-5
- **Made-by:** lease-dGradedGrowth
- **Origin:** written
