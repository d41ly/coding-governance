# TOOL-dIndexedDesign-46 deviation 635 — the edge from unit 20 to unit 13 was never written, and the order held without it

**Serves:** deviation TOOL-dIndexedDesign-46

- **Departs from:** `TOOL-dIndexedDesign-46@rev-6` [§2 S5]
- **Hand-off:** spec-to-code
- **Before:** the build run's cross-read before its first code pass adds a consumes-from edge from TOOL-dIndexedDesign-20 to TOOL-dIndexedDesign-13
- **After:** no edge stands in either spec at the commit before the pass of TOOL-dIndexedDesign-13, or since; both units are CLOSED and frozen, so this pass adds none; the pass of TOOL-dIndexedDesign-13 precedes that of TOOL-dIndexedDesign-20
- **Cause:** builder discovery
- **Reason:** the act was the main loop's, ahead of this unit, and it did not run; half of AC4 is observed and the other half cannot be
- **Evidence:** memory/builds/dIndexedDesign/spec/2026-10-28-spec-TOOL-dIndexedDesign-20.md#consumes-from
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dIndexedDesign under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dIndexedDesign-46
- **Made-by:** lease-dIndexedDesign
- **Origin:** written
