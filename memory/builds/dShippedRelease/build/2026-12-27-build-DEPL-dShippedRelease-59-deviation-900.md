# DEPL-dShippedRelease-59 deviation 900 — AC3 names a slug the slug grammar refuses

**Serves:** deviation DEPL-dShippedRelease-59

- **Departs from:** `DEPL-dShippedRelease-59@rev-5` [6, AC3]
- **Hand-off:** spec-to-code
- **Before:** `admit --slug fy` runs with no entry and a head queued, and the queue ref gains `fy`.
- **After:** The case `engine-records-unqueued` asks for `tNext`. For `fy` the write of an entry is refused by `check_slug`, so `admit` exits 2.
- **Cause:** builder discovery
- **Reason:** The slug grammar takes no name of two letters, and every row of the queue passes it.
- **Evidence:** `tools/loop/breakpoints.py#check_slug`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-59
- **Made-by:** lease-dShippedRelease
- **Origin:** written
