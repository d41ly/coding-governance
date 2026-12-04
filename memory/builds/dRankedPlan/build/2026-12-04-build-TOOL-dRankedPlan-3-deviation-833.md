# TOOL-dRankedPlan-3 deviation 833 — dRankedPlan gains dIndexedDesign as a parent (E6), at the owner's ruling

**Serves:** deviation TOOL-dRankedPlan-3

- **Departs from:** dRankedPlan [chain]
- **Hand-off:** design-revised
- **Before:** v2's `[chain]` row for dRankedPlan names its parents as dDeclaredLoop, dTotalRecall, dBoundRoles, dWellOiledMachine.
- **After:** the row adds dIndexedDesign to its parents in v2's `[chain]` and in its README's `parents:`, so those units consume TOOL-dIndexedDesign-1's witness-reader contract instead of building their own route.
- **Cause:** owner ruling
- **Reason:** E6 of the ask fold: dRankedPlan's units that arm a stand-in item read the witness-reader contract, which TOOL-dIndexedDesign-1 builds under the fold. Without the edge, dRankedPlan would build a second copy of a deliverable its sibling already specs, and two builds would write one surface.
- **Evidence:** the held-edges table and its measured cost in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`: the two-node makespan stays at 98 units (DERIVED: the schedule script over a probe of v2 with each edge).
- **Risk:** additive
- **Approver:** owner, decision PLAY-dClosedLoop-1005, "Yes, approve E1–E6", quoted in `memory/builds/dClosedLoop/prompts/2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges.md`
- **Follow-through:** ask TOOL-dIndexedDesign-23
- **Caused-by:** PLAY-dClosedLoop-1
- **Made-by:** owner
