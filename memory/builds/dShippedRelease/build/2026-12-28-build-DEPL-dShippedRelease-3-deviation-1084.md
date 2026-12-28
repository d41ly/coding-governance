# DEPL-dShippedRelease-3 deviation 1084 — an event record.<kind> registers beside landed, since a shipped row names two

**Serves:** deviation DEPL-dShippedRelease-3

- **Departs from:** `DEPL-dShippedRelease-3@rev-5` [2 Scope S13]
- **Hand-off:** spec-to-code
- **Before:** check_cadence_row refuses an event outside CADENCE_EVENTS = (landed,), naming the row.
- **After:** An event is landed, which wakes a row, or a record kind's tag, record.<kind>, which wakes nothing yet. Any other is refused, pushed among them. The shipped row release registers.
- **Cause:** builder discovery
- **Reason:** The row release of DEPL-dShippedRelease-15 names record.release and record.release-exit, so the text as written would refuse the release tick.
- **Evidence:** `tools/runtime/cadence.py#check_cadence_row`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-3
- **Made-by:** lease-dShippedRelease
- **Origin:** written
