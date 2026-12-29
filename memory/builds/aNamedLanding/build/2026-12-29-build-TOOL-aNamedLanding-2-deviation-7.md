# TOOL-aNamedLanding-2 deviation 7 — three readers withhold their answer where the declaration went unread

**Serves:** deviation TOOL-aNamedLanding-2

- **Departs from:** `TOOL-aNamedLanding-2@rev-2` [§4 The four readers]
- **Hand-off:** spec-to-code
- **Before:** where the commit is absent `read_advertised_tip` keeps today's reason, ref and sha, `read_advertised_head` makes today's comparison and gives today's reason, and `check-unattended.sh` leaves `ADV_HEAD_OK` at 0 and keeps `ADV_NAME`
- **After:** with `LT_UNKNOWN` set the first empties the ref and sha and gives the reason, so `derive_refreshed_at` records `unobserved`; the second gives the reason ahead of the comparison with `GATE_PUSH_BASE`; the third empties `ADV_NAME`, says why on the report channel, and check 19 skips. `observe_anchor` hands over no ref and is as it was, since checks 29 and 30 refuse there. Without the flag each is the table's row
- **Cause:** review finding
- **Reason:** finding M3: `refreshed-at` named a tip of the wrong branch, check 19 excluded the local default branch, and both history legs widened for a misleading reason. The report also names the local arm of check 15. That arm does not run while the advertised tip is absent, so nothing changes there and no arm covers it
- **Evidence:** the same arms, each with a control that declares nothing and is green on both sides
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass of TOOL-aNamedLanding-2 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-2
- **Made-by:** owner
- **Origin:** written
