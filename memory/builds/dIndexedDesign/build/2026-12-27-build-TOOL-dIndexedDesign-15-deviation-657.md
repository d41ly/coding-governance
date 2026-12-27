# TOOL-dIndexedDesign-15 deviation 657 — the plan check reads a closed unit as done, and context counts foreign overlaps

**Serves:** deviation TOOL-dIndexedDesign-15

- **Departs from:** `TOOL-dIndexedDesign-15@rev-6` [§2 S2 and S3]
- **Hand-off:** spec-to-code
- **Before:** check derives the units from the non-terminal specs, and context prints one line per overlap with another build
- **After:** check reads every planned unit and takes a terminal one as done, still refusing one the build does not hold; context prints one line per other build with its overlaps and the unacknowledged ones counted
- **Cause:** review finding
- **Reason:** a plan went red as soon as one of its units closed, and the overlap list was too long for a planner to read
- **Evidence:** `tools/memory-tree/plan_streams.py#check_stream_pairing`
- **Risk:** additive
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-15
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
