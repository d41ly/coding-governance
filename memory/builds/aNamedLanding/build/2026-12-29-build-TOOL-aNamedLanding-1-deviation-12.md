# TOOL-aNamedLanding-1 deviation 12 — the lander's stop claims only what holds on every attempt

**Serves:** deviation TOOL-aNamedLanding-1

- **Departs from:** `TOOL-aNamedLanding-1@rev-4` [§2 S7, §4 The readers, §5, §7]
- **Hand-off:** spec-to-code
- **Before:** `check_landing_branch` stops before the merge, and its stop names the landing branch now and the one it was landing on
- **After:** it stops before the merge of its own attempt. Each of its three messages says that nothing was pushed and that any merge an earlier attempt of the run made is still on the checked-out branch, and `help/landing.md` says the same. The stop drops no commit, as before
- **Cause:** review finding
- **Reason:** item L1 of the closing review's round 2 report: the check runs on every attempt, so a declaration pushed while the first attempt's gate ran stopped the second one with the first one's merge on the branch, under a message that nothing was merged
- **Evidence:** row 124 of `tools/push-main.test.sh`, and the test in `check_declared` that refuses the old words in rows 117 to 124, red over the lander of 3308df2e81
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-1
- **Made-by:** owner
- **Origin:** written
