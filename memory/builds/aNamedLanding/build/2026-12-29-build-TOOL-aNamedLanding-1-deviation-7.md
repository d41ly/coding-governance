# TOOL-aNamedLanding-1 deviation 7 — the lander asks for the landing branch again after its fetch

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-3` [§2 S1, §4 The readers, §4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** the ladder's shell globals are RR_REMOTE, RR_BRANCH, RR_OBSERVED, RR_LANDING and RR_WHY, and `tools/push-main.sh` is a carrier of the block that needs no edit of its own
- **After:** the block also answers `RR_HEAD`, the tracking ref the remote's HEAD names before any hop. `tools/push-main.sh#check_landing_branch` fetches that branch where it is not the one being landed on, asks the ladder again, and stops before the merge on a refusal or another answer. It runs in the attended loop and in `read_tip_object`
- **Cause:** review finding
- **Reason:** finding H1 of the closing review's round 1 report: the lander's own fetch can bring the declaration in, and the hook, which asks after it, then sees no landing and runs no bar. The ladder gives the pointer's ref because a direct read of it in the lander is what the gate of S6 refuses
- **Evidence:** `tools/push-main.sh#check_landing_branch`; rows 117 to 123b of `tools/push-main.test.sh`, five of the eight red over 2569c1d0bf
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
