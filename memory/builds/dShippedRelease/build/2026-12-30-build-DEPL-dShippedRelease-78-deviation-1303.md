# DEPL-dShippedRelease-78 deviation 1303 — the tick of a session's start is wired in gov's own table by this commit

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S49, 6 AC39]
- **Hand-off:** spec-to-code
- **Before:** DEPL-dShippedRelease-3 left the table as it was, the call owed after the landing.
- **After:** The row stands in `.claude/hook-packs.json`, written by `settings-merge.py`. From the merge on, a session that starts in a checkout of this tree runs the cadence tick.
- **Cause:** builder discovery
- **Reason:** The item and its criterion ask for the row. A cut reads landing records alone, and none exists before this build lands.
- **Evidence:** `.claude/hook-packs.json#session-tick`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
