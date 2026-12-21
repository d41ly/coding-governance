# TOOL-dQuickFold-1 deviation 1 — the already-folded search reads a stem only where no digit continues it

**Serves:** deviation TOOL-dQuickFold-1

- **Departs from:** `TOOL-dQuickFold-1@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** §4 step 6 searches each record's stem in the Revision log section's text
- **After:** step 6 matches a stem only where no digit precedes or follows it, so deviation-1 is not read as named inside deviation-15
- **Cause:** builder discovery
- **Reason:** a plain substring search reads the stem of deviation 1 inside the stem of deviation 15, so a log naming 15 would answer already folded for 1 and the fold would never be made
- **Evidence:** tools/memory-tree/build_records.py#write_spec_fold
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dQuickFold under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dQuickFold-1
- **Made-by:** lease-dQuickFold
