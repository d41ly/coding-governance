# TOOL-dIndexedDesign-16 deviation 680 — the audited hand-out orders the revision bump a promoted blocker leaves unmade

**Serves:** deviation TOOL-dIndexedDesign-16

- **Departs from:** `TOOL-dIndexedDesign-16@rev-8` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** the spec has the audit read coverage beside its lenses and says nothing of a unit that audit blocked; the review's fix for M5 clears such a unit by its fold's revision bump and a new reading
- **After:** where the blocker was promoted and no fold or sibling edit moved the spec it is about, the hand-out orders that spec bumped, its revision-log line naming the promoted unit and citing the audit's record, and lists it in the coverage-only review; a built unit is left out, its spec being frozen
- **Cause:** builder discovery
- **Reason:** a promotion edits no spec but the new one, so the blocked revision stands, a further reading at it clears nothing, and under design.coverage refuse the unit is never dispatched
- **Evidence:** `tools/memory-tree/gen_build_index.py#read_lens_readings`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
