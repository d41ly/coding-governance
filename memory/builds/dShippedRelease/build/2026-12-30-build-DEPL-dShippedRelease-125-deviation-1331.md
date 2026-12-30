# DEPL-dShippedRelease-125 deviation 1331 — the lock and the end of a late landing

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-125@rev-11` [2 S42, S43, 6 AC31, AC32]
- **Hand-off:** spec-to-code
- **Before:** A second call prints that a late landing is in flight, and a signal ends the call within a second.
- **After:** SUPERSEDED by DEPL-dShippedRelease-68, deviation 905: the second call prints that another close of the build holds the lock, exit 3, and a shell of its own takes the worktree away and leaves the driver's trap alone. Nothing was written here, and the time a signal takes was not measured.
- **Cause:** builder discovery
- **Reason:** The behaviour asked for stands under other words, and DEPL-dShippedRelease-138 asks for the measured one.
- **Evidence:** `tools/unattended/unattended.sh#run_late_records_landing`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
