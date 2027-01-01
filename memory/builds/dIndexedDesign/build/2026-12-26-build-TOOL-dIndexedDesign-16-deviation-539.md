# TOOL-dIndexedDesign-16 deviation 539 — a coverage reading that found nothing is the caller's to record

**Serves:** deviation TOOL-dIndexedDesign-16

- **Departs from:** `TOOL-dIndexedDesign-16@rev-7` [§2 S8]
- **Hand-off:** spec-to-code
- **Before:** the coverage-only run writes its coverage-lens record, and the audit's record says it read coverage
- **After:** the review harness writes a record only through its synthesis, which a run confirming nothing never reaches, so the build harness hands the caller the coverage-lens record to write, its lines and the review-shape line spelled, and adds that shape line to the record it already asks for after a clean audit
- **Cause:** builder discovery
- **Reason:** a faithful spec is the case that finds nothing, and with no record its unit would stand refused at the exit; the clean audit's record is the caller's for the same reason, and without the shape line it is no coverage reading
- **Evidence:** `tools/workflows/unattended-build.template.js#coverageReading`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-16
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
