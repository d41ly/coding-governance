# TOOL-dIndexedDesign-2 deviation 550 — a build that meets no other build records none

**Serves:** deviation TOOL-dIndexedDesign-2

- **Departs from:** `TOOL-dIndexedDesign-2@rev-6` [§2 S6]
- **Hand-off:** spec-to-code
- **Before:** the overlap record's Serves line names each unit of the build with a row, and nothing is said of a build with no row
- **After:** such a build's record holds the one row none and serves every live unit of the build; every record also carries a Caused-by line
- **Cause:** builder discovery
- **Reason:** the overlap record is the witness of item.design.overlaps, which a build with no overlap could otherwise never hold, and every record names its cause
- **Evidence:** `tools/memory-tree/design_lib.py#write_overlap_record`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-2
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
