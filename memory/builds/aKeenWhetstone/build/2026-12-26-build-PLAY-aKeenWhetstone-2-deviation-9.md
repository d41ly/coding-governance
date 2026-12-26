# PLAY-aKeenWhetstone-2 deviation 9 — the closing review's fixes can stand on top of plan B's and plan D's improvements when the suites run

**Serves:** deviation PLAY-aKeenWhetstone-2

- **Departs from:** PLAY-aKeenWhetstone-2@rev-1 [§4]
- **Hand-off:** code-to-record
- **Before:** the `Proof runs at` cells of plans B and D, lines 57 and 97 of `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md`, read "the added unit's own pass, except Suites, which are read at `VERIFYING`, with no later pass of the build on top".
- **After:** both cells read "the added unit's own pass, except Suites, which are read at `VERIFYING`, with only the closing review's fixes on top". The plans record keeps its bytes, and this record is the correction. The comparison says the same in its sections 2 and 5.
- **Cause:** review finding
- **Reason:** both plans run the added unit before the closing review, and section M8 of the build method repairs the review's findings in a later pass. The replay cannot show that, because it places the look at the landing, so its zero held suite share for these plans comes from the model.
- **Evidence:** item M4 of the closing review, round 1, and `late_fix` in `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-15-sensitivity.json`: 6 of 70 flights end in a pass that names the closing review, with 48 of plan B's 642 looks, and 11 of 70 with 95 looks where a fix pass or a review round counts too. L2's limit is half, so no verdict changes. (DERIVED from the sensitivity script, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-3
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
