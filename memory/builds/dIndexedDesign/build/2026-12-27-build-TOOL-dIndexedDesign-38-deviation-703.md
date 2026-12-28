# TOOL-dIndexedDesign-38 deviation 703 — the hand-off criterion carries the condition its scope item gained

**Serves:** deviation TOOL-dIndexedDesign-38

- **Departs from:** `TOOL-dIndexedDesign-38@rev-11` [§6 AC20]
- **Hand-off:** spec-to-code
- **Before:** AC20 has a record with the verdict BLOCKED print blocked for the unit it pins, whichever unit its blockers name
- **After:** AC20 has it print blocked where that record's blockers name the unit, or where the named units cannot be told apart, as S26 states
- **Cause:** builder discovery
- **Reason:** S26 moved with the reader, and the criterion that observes it still stated the wider rule
- **Evidence:** `tools/memory-tree/gen_build_index.py#cmd_audit_pins`
- **Risk:** loosening
- **Approver:** author, the unattended run of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
