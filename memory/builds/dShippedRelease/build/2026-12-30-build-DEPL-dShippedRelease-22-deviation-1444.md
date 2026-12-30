# DEPL-dShippedRelease-22 deviation 1444 — the daily release tick runs on the host a session's start is

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-15@rev-9` [2 S13]
- **Hand-off:** spec-to-code
- **Before:** The `point.cadence-items` row `release` carries `host-key = "run.host"`, so the scheduled node tick runs it once a day.
- **After:** The row carries `host-key = "kits.host"`, as the other cadence rows do. Its default is the start of a session. Under `os-scheduler` the tick holds no session, so the row takes no lease and runs nothing, and `help/release.md` says so.
- **Cause:** builder discovery
- **Reason:** The closing review's H7: the node tick starts the cadence with no session id and the driver refuses every lease without one, so the row never ran where the page promised it.
- **Evidence:** `tools/integrations/release_fixture.py#check_cadence_row`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
