# TOOL-dIndexedDesign-14 deviation 532 — dIndexedDesign gains dFurnishedOrders as a parent (E3), at the owner's ruling

**Serves:** deviation TOOL-dIndexedDesign-14

- **Departs from:** dIndexedDesign [chain]
- **Hand-off:** design-revised
- **Before:** v2's `[chain]` row for dIndexedDesign names its parents as dDeclaredLoop, dTotalRecall, dKeptSession, dBoundRoles, dLinkedLibrary.
- **After:** the row adds dFurnishedOrders to its parents in v2's `[chain]` and in its README's `parents:`, so unit 14 re-cites the slot to TOOL-dFurnishedOrders-4 S2 and drops its wait.
- **Cause:** owner ruling
- **Reason:** E3 of the ask fold: unit 14 reads the `bug-classes` work-order slot, which TOOL-dFurnishedOrders-4 S2 builds. Without the edge, dIndexedDesign would build a second copy of a deliverable its sibling already specs, and two builds would write one surface.
- **Evidence:** the held-edges table and its measured cost in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`: the two-node makespan stays at 98 units (DERIVED: the schedule script over a probe of v2 with each edge).
- **Risk:** additive
- **Approver:** owner, decision PLAY-dClosedLoop-1005, "Yes, approve E1–E6", quoted in `memory/builds/dClosedLoop/prompts/2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges.md`
- **Follow-through:** ask TOOL-dIndexedDesign-28
- **Caused-by:** PLAY-dClosedLoop-1
- **Made-by:** owner
