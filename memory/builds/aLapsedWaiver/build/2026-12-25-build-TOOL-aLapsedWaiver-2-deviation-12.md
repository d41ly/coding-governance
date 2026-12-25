# TOOL-aLapsedWaiver-2 deviation 12 — the lander hands the remote it chose to its merge and to its regeneration

**Serves:** deviation TOOL-aLapsedWaiver-2

- **Departs from:** TOOL-aLapsedWaiver-2@rev-3 [3. Non-goals]
- **Hand-off:** spec-to-code
- **Before:** the unit edits one message of `tools/push-main.sh` and nothing else in it, and TOOL-aLapsedWaiver-3 does not edit it.
- **After:** `run_regen` and the `git merge` of `write_prepared_merge` start with `GOV_REMOTE` set to the remote that the lander resolved on the branch.
- **Cause:** review finding
- **Reason:** both run with HEAD detached. There the ladder has no branch to read, and of two remotes it chooses none, so `--debt-write` wrote nothing at each landing and nobody saw it. The gov-first walk of `run_gov_first` stays as it was. Beside a govkit deployer and with two remotes it refuses the whole prepare, with `GOV_REMOTE` handed to it as well, since the witnesses of its steps start without that variable. That is a fault of its own, older than this unit.
- **Evidence:** item M4 of `memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round1.md`, and arm 28b of `tools/push-main.test.sh`, which fails with either hand-over cut, in a clone with no deployer.
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aLapsedWaiver-2, under `build.divergence` at `proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLapsedWaiver-2
- **Made-by:** owner
- **Origin:** written
