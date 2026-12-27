# DEPL-dShippedRelease-92 deviation 919 — the two cases are names of one world, and AC2 plants five shapes

**Serves:** deviation DEPL-dShippedRelease-92

- **Departs from:** `DEPL-dShippedRelease-92@rev-3` [2 S3, 6 AC1 and AC2]
- **Hand-off:** spec-to-code
- **Before:** Each `engine-records-` case commits a snapshot of its own, and `engine-records-foreign` plants a commit touching `tools/x` or a snapshot naming another slug.
- **After:** Both cases name the case `engine-records`, whose walk commits the recommendation and the snapshot once at the defaults, and that tip is now landed. The product path is `own/x`. A snapshot with a path outside the folder, a slug that only begins like the build's and a snapshot naming a unit are planted beside the two.
- **Cause:** builder discovery
- **Reason:** The walk is the dear step of the fixture. The kits' folder is excluded from git in the clone that lands, so a file planted under it would make an empty commit and the check would read nothing.
- **Evidence:** `tools/loop/deploy_fixture.py#check_records_range`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-92
- **Made-by:** lease-dShippedRelease
- **Origin:** written
