# TOOL-dMendedShelf-10 deviation 23 — no block is stranded: the floor counts passed assertions, so the eight missing are the eighteen reds

**Serves:** deviation TOOL-dMendedShelf-10

- **Departs from:** `TOOL-dMendedShelf-10@rev-2` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** the pass finds what strands the eight missing assertions and fixes each stranded block at its early exit or throw
- **After:** no block or exit moves: the held run printed 632 passed and 18 failed, 650 run, and the floor reads the passed figure, so the 18 arms passing bring it to 650
- **Cause:** builder discovery
- **Reason:** the suite takes executed from the summary line's passed count, so an arm that runs and fails is counted missing; every arm block of the held run printed, the summary line closed the run, and no die() line or HARNESS-BROKEN line appears in it
- **Evidence:** tools/workflows/tier2-review.test.sh@2e7126e6:4175
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-10
- **Made-by:** lease-dMendedShelf
- **Origin:** written
