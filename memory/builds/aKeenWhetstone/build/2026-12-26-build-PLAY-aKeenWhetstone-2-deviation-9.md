# PLAY-aKeenWhetstone-2 deviation 9 — the closing review's fixes can stand on top of plan B's and plan D's improvements when the suites run

**Serves:** deviation PLAY-aKeenWhetstone-2

- **Departs from:** PLAY-aKeenWhetstone-2@rev-1 [§4]
- **Hand-off:** code-to-record
- **Before:** the `Proof runs at` cells of plans B and D, lines 57 and 97 of `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-1-plans.md`, read "the added unit's own pass, except Suites, which are read at `VERIFYING`, with no later pass of the build on top".
- **After:** both cells read "the added unit's own pass, except Suites, which are read at `VERIFYING`, with the closing review's fixes, and any pass after them, on top". The plans record keeps its bytes, and this record is the correction. The comparison says the same in its sections 2 and 5.
- **Cause:** review finding
- **Reason:** both plans run the added unit before the closing review, and section M8 of the build method repairs the review's findings in a later pass. The replay cannot show that, because it places the look at the landing, so its zero held suite share for these plans comes from the model.
- **Evidence:** item M4 of the closing review's round 1, items M2 and L1 of its round 2, and `late_fix` in `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-3-15-sensitivity.json`: 14 of 70 flights hold a pass that names the closing review, at any place, with 260 of plan B's 642 looks, which is 40.5%. The count reads commit subjects, so it is a minimum: a review fix whose subject does not name the closing review is missed. An earlier form of this record tested only the last pass of a flight and gave 6 flights and 48 looks. L2's limit is half, and no verdict changes. (DERIVED from the sensitivity script, node a, 2026-12-26)
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-3
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
