# TOOL-aProppedDoor-4 deviation 42 — the unit owes the leg runtime selftest, whose guard now covers the two Skills

**Serves:** deviation TOOL-aProppedDoor-4

- **Departs from:** `TOOL-aProppedDoor-4@rev-2` [§7]
- **Hand-off:** spec-revised
- **Before:** §7 names no leg runtime selftest.
- **After:** §7 names it.
- **Cause:** builder discovery
- **Reason:** 2026-12-26-build-TOOL-aProppedDoor-7-deviation-37 widened that leg's guard over the two Skills this unit writes, so the unit owes the leg.
- **Evidence:** TOOL-aProppedDoor-4's spec changed at 886d5d28; this record was written after it, when the bar at 1d8c95f6 asked for it.
- **Risk:** stricter
- **Approver:** author, the run's main loop, under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
