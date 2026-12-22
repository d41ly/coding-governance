# TOOL-dOwnedPocket-2 deviation 1 — the selftest's if/elif chain already reached `shows` for a passing red plant, and a plant in two tables ran twice

**Serves:** deviation TOOL-dOwnedPocket-2

- **Departs from:** TOOL-dOwnedPocket-2@rev-1 [4. Design / The selftest tables]
- **Hand-off:** spec-to-code
- **Before:** the spec says the chain in run_selftest never reaches `shows` for a plant in `want` (record_kinds.py@99b9cabf5d8e:2805), so the `shows` test must leave the chain for pocket-owned's new `shows` row to run
- **After:** at 99b9cabf5d8e the `want` arm is `if plant in want and not (...)`, so a red plant whose exit check passes falls through every later `elif` to the `shows` test; no plant sat in both tables, so nothing showed it. The `shows` test is moved out of the chain as designed, into an `else` that runs the green terms and then `shows` once the exit check passed. The run list `table` is also deduplicated with dict.fromkeys, since pocket-owned is now in both `shows` and `want` and would otherwise run its fixture twice
- **Cause:** builder discovery
- **Reason:** the design's outcome holds either way; the restructure keeps that outcome explicit, and the dedup is what a plant's second table row needs so the held suite does not pay for one fixture twice
- **Evidence:** tools/memory-tree/record_kinds.py#run_selftest; tools/memory-tree/record_kinds.py@99b9cabf5d8e:2797 to :2806
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dOwnedPocket under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dOwnedPocket-2
- **Made-by:** lease-dOwnedPocket
- **Origin:** written
