# DEPL-dShippedRelease-126 deviation 1267 — the case of a refused answer stands in the deployer's own matrix and calls the mint in its own process

**Serves:** deviation DEPL-dShippedRelease-126

- **Departs from:** `DEPL-dShippedRelease-126@rev-8` [6 AC3, 7]
- **Hand-off:** spec-to-code
- **Before:** `python ci_emit.py --fixture --case mint-answer-dash` runs `mint` over the fixture, and with `target_context` restored the case exits 2.
- **After:** `python tools/govkit/matrix.py --case mint-answer-dash` does. It calls `cmd_mint` in its own process and reads a Refusal as the exit 2 that `main` gives it. The case itself then exits 1, as each case of that file does, and quotes `answers.stream_ownership`. A first row asserts that the planted answer is refused by a target context at all. The kit of the fixture has a home that is not its id, so a context with the answers left out misses too.
- **Cause:** builder discovery
- **Reason:** The emitter ships and an adopter has no `mint`. DEPL-dShippedRelease-140 moves the case to `MINT_CASES`, so it is written there once. In one process it takes seconds.
- **Evidence:** tools/govkit/matrix.py#check_answer_dash
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-126
- **Made-by:** lease-dShippedRelease
- **Origin:** written
