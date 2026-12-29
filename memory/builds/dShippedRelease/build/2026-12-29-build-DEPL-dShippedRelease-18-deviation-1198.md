# DEPL-dShippedRelease-18 deviation 1198 — a cut with nothing to cut asks nothing

**Serves:** deviation DEPL-dShippedRelease-18

- **Departs from:** `DEPL-dShippedRelease-18@rev-4` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** The record is read after the commit is resolved and before the notes are derived. The text does not say what comes first where nothing landed since the last release.
- **After:** It is read after the span of landings and before the number, the notes and the tag. A cut with no landing still prints that nothing landed and exits 0, and a dead probe still refuses first.
- **Cause:** builder discovery
- **Reason:** Each landed refusal keeps its place, and an owner is not asked about a release nobody would cut.
- **Evidence:** `tools/govkit/kit_release.py#run_cut`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-18
- **Made-by:** lease-dShippedRelease
- **Origin:** written
