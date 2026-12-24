# TOOL-dSteadyHold-8 deviation 26 — the latest-records reader resolves the retired journal kind

**Serves:** deviation TOOL-dSteadyHold-8

- **Departs from:** `TOOL-dSteadyHold-8@rev-1` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S4 leaves the pointers-render plant's records row unclassed, and Files touched names no memory-tree file
- **After:** gen_build_index.py --latest-records reads each kind through resolve_kind, so a record bound as journal counts as log, and the plant expects that kind
- **Cause:** builder discovery
- **Reason:** the plant's red is a defect of the reader: a build whose records carry the retired token lost them from its card
- **Evidence:** tools/memory-tree/gen_build_index.py#cmd_latest_records
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSteadyHold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSteadyHold-8
- **Made-by:** lease-dSteadyHold
- **Origin:** written
