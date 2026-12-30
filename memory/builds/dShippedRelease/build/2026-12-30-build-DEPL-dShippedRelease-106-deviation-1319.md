# DEPL-dShippedRelease-106 deviation 1319 — the lander writes the refused exit for a landing typed by hand alone

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S11, S12, S56, 6 AC5]
- **Hand-off:** spec-to-code
- **Before:** The exit row is written from the lander's `refused` path through `queue-exit`.
- **After:** It is, for each tree of the build still standing, so `queue-exit` takes no tree there. Under `land`, which names `GOV_ADMIT_MARK`, the lander leaves the row to it. `admission-error` is the exit 3 of `land`, its ticket given back, and its item offers `land-again` and `stop-landing`, which run nothing.
- **Cause:** builder discovery
- **Reason:** Two writers of one row would write it twice, and a build prepared again has queued more than one tree.
- **Evidence:** `tools/push-main.sh#write_queue_leave`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
