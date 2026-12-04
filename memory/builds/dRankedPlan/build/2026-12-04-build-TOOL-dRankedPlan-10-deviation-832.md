# TOOL-dRankedPlan-10 deviation 832 — dRankedPlan gains dWellOiledMachine as a parent (E2), at the owner's ruling

**Serves:** deviation TOOL-dRankedPlan-10

- **Departs from:** dRankedPlan [chain]
- **Hand-off:** design-revised
- **Before:** v2's `[chain]` row for dRankedPlan names its parents as dDeclaredLoop, dTotalRecall, dBoundRoles.
- **After:** the row adds dWellOiledMachine to its parents in v2's `[chain]` and in its README's `parents:`, so unit 10 writes the fixed row over dWellOiledMachine's declared item and drops its ask on dDeclaredLoop.
- **Cause:** owner ruling
- **Reason:** E2 of the ask fold: unit 10 writes the fixed row of `item.entry.intake`, an item dWellOiledMachine declares. Without the edge, dRankedPlan would build a second copy of a deliverable its sibling already specs, and two builds would write one surface.
- **Evidence:** the held-edges table and its measured cost in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`: the two-node makespan stays at 98 units (DERIVED: the schedule script over a probe of v2 with each edge).
- **Risk:** additive
- **Approver:** owner, decision PLAY-dClosedLoop-1005, "Yes, approve E1–E6", quoted in `memory/builds/dClosedLoop/prompts/2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges.md`
- **Follow-through:** ask TOOL-dDeclaredLoop-108
- **Caused-by:** PLAY-dClosedLoop-1
- **Made-by:** owner
