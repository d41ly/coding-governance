# DEPL-dShippedRelease-125 deviation 1405 — the landed wake looks for the newest landing on the branch and not at its tip

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-3@rev-6` [2 S13]
- **Hand-off:** spec-to-code
- **Before:** The tick asks whether the advertised tip of the default branch has a landing record, and wakes the row once for that tip.
- **After:** It takes the newest commit of the first-parent line that has a record, at the most `LANDED_WALK` commits back, and wakes the row once for that commit. The tip is fetched where this clone lacks it and it has no record itself.
- **Cause:** builder discovery
- **Reason:** The closing review's M9: a build lands its records on top of its landing, and that commit has no landing record, so a landing whose walk ended ahead of the next tick woke nothing until the next day.
- **Evidence:** `tools/runtime/cadence.py#read_newest_landing`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
