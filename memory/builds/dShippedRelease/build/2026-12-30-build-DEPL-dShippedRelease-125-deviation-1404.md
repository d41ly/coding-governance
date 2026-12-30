# DEPL-dShippedRelease-125 deviation 1404 — a landing that found its commit held takes out the entries that commit holds, and no other

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-93@rev-4` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** The lander writes an exit row with the why `landed` for every landed class, `nothing-pushed` among them, and that row passes over every earlier entry of the build.
- **After:** Under `nothing-pushed` the lander asks `queue-exit --sha <landed sha> --why contained`, which writes one row for each tree of the standing entries whose own commit is the landed one or an ancestor of it. The whole-build row is written where this run landed the commit, and nowhere else.
- **Cause:** builder discovery
- **Reason:** The closing review's M7 and M2: a landing repeated by hand took the place of the build's next run, and an attended landing with nothing of its own took the place of a build it never landed.
- **Evidence:** `tools/push-main.sh#write_queue_leave`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
