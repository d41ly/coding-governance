# PLAY-aKeenWhetstone-2 deviation 5 — a touch that deletes its file is no look and stands outside coverage

**Serves:** deviation PLAY-aKeenWhetstone-2

- **Departs from:** PLAY-aKeenWhetstone-2@rev-1 [§4]
- **Hand-off:** spec-to-code
- **Before:** plan A looks at each touch, and coverage is the share of touches whose file is looked at.
- **After:** a touch that leaves no file is counted among the touches, is a look of no plan, and is left out of coverage on both sides; the replay prints how many there are.
- **Cause:** builder discovery
- **Reason:** a deleted file has no version to read or improve, so a look at it would count an improvement that cannot exist and would raise the figures of plan A.
- **Evidence:** the replay counts such touches at 04dc1950eb under deleting_touches, and the pinned populations of section 4 stay as they are. (DERIVED from the builder's probe, node a, 2026-12-26)
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aKeenWhetstone under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** PLAY-aKeenWhetstone-2
- **Made-by:** lease-aKeenWhetstone
- **Origin:** written
