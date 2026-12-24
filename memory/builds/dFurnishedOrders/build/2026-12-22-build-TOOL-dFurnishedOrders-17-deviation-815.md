# TOOL-dFurnishedOrders-17 deviation 815 — the code reader is asked only for the seed's files HEAD tracks

**Serves:** deviation TOOL-dFurnishedOrders-17

- **Departs from:** `TOOL-dFurnishedOrders-17@rev-5` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S3 hands the seed's paths to the neighbourhood reader as they stand, and section 5 counts four subprocesses
- **After:** render_code_slot first keeps the seed's files HEAD tracks, a directory standing for each file under it, by one git run more, and reads searched-empty where HEAD holds none; the seed itself is resolved once per order, shared with the legacy slot
- **Cause:** builder discovery
- **Reason:** The landed reader refuses the whole call with exit 2 for one path HEAD does not track, so any write set naming a new file or a folder would read as no code record installed
- **Evidence:** `tools/roles/roles_lib.py#read_tracked_paths`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFurnishedOrders under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFurnishedOrders-17
- **Made-by:** lease-dFurnishedOrders
- **Origin:** written
