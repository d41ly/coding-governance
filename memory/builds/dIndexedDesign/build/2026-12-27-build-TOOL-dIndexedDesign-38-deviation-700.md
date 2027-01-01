# TOOL-dIndexedDesign-38 deviation 700 — a blocked audit holds the units its blockers name at the hand-off too

**Serves:** deviation TOOL-dIndexedDesign-38

- **Departs from:** `TOOL-dIndexedDesign-38@rev-10` [§2 S26]
- **Hand-off:** spec-to-code
- **Before:** S26 reads a unit blocked where its highest pin is a record's whose verdict is BLOCKED, whichever unit the blocker names
- **After:** --audit-pins reads it blocked where that record's blockers name the unit, or where the named units cannot be told apart, an audit with no review-shape line that reads included, by the one function the Design exit asks
- **Cause:** builder discovery
- **Reason:** the review's round 2, M2: two readers gave two answers over one audit, so the coverage read cleared a unit the hand-off refused
- **Evidence:** `tools/memory-tree/gen_build_index.py#cmd_audit_pins`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
