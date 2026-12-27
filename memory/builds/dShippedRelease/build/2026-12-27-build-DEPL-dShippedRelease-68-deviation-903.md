# DEPL-dShippedRelease-68 deviation 903 — a late transition is followed by its card, so the records test admits the card's commit

**Serves:** deviation DEPL-dShippedRelease-68

- **Departs from:** `DEPL-dShippedRelease-68@rev-5` [2, S1]
- **Hand-off:** spec-to-code
- **Before:** The lander refuses the mode unless `test_records_landing` holds, with that test as DEPL-dShippedRelease-59 left it.
- **After:** `test_records_landing` also admits a commit with the subject `card snapshot(<slug>): `, inside the build folder as every other. This is the second arm of DEPL-dShippedRelease-92 S1, whose split into `test_records_commit` and whose cases stay with that unit.
- **Cause:** builder discovery
- **Reason:** `loop_transition.py record` saves the build card in a commit of its own after a terminal move, which the catalogue's defaults keep on, so the late landing always holds that commit and the unchanged test refused AC1.
- **Evidence:** `tools/loop/deploy_items.py#test_records_landing`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-68
- **Made-by:** lease-dShippedRelease
- **Origin:** written
