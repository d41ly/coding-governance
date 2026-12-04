# TOOL-dFurnishedOrders-18 deviation 612 — dFurnishedOrders gains dLinkedLibrary as a parent (E4), at the owner's ruling

**Serves:** deviation TOOL-dFurnishedOrders-18

- **Departs from:** dFurnishedOrders [chain]
- **Hand-off:** design-revised
- **Before:** v2's `[chain]` row for dFurnishedOrders names its parents as dBoundRoles.
- **After:** the row adds dLinkedLibrary to its parents in v2's `[chain]` and in its README's `parents:`, so unit 18 consumes dLinkedLibrary's fold of the same deliverable instead of building a second copy.
- **Cause:** owner ruling
- **Reason:** E4 of the ask fold: unit 18 reads the `feature` namespace row with role `selects` and the feature-tag reader, which dLinkedLibrary's fold builds. Without the edge, dFurnishedOrders would build a second copy of a deliverable its sibling already specs, and two builds would write one surface.
- **Evidence:** the held-edges table and its measured cost in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`: the two-node makespan stays at 98 units (DERIVED: the schedule script over a probe of v2 with each edge).
- **Risk:** additive
- **Approver:** owner, decision PLAY-dClosedLoop-1005, "Yes, approve E1–E6", quoted in `memory/builds/dClosedLoop/prompts/2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges.md`
- **Follow-through:** ask TOOL-dLinkedLibrary-34
- **Caused-by:** PLAY-dClosedLoop-1
- **Made-by:** owner
