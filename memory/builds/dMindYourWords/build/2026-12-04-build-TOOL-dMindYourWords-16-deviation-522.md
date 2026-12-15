# TOOL-dMindYourWords-16 deviation 522 — dMindYourWords gains dTendedCadence as a parent (E5), at the owner's ruling

**Serves:** deviation TOOL-dMindYourWords-16

- **Departs from:** dMindYourWords [chain]
- **Hand-off:** design-revised
- **Before:** v2's `[chain]` row for dMindYourWords names its parents as dWellOiledMachine, dWitnessedBar, dLinkedLibrary, dFurnishedOrders.
- **After:** the row adds dTendedCadence to its parents in v2's `[chain]` and in its README's `parents:`, so TOOL-dMindYourWords-16 builds its legs on TOOL-dTendedCadence-18's `run_signal_leg`, and -18 drops its wait.
- **Cause:** owner ruling
- **Reason:** E5 of the ask fold: TOOL-dMindYourWords-16's legs are built on TOOL-dTendedCadence-18's `run_signal_leg`, and -18 waited on them. Without the edge, dMindYourWords would build a second copy of a deliverable its sibling already specs, and two builds would write one surface.
- **Evidence:** the held-edges table and its measured cost in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`: the two-node makespan stays at 98 units (DERIVED: the schedule script over a probe of v2 with each edge).
- **Risk:** additive
- **Approver:** owner, decision PLAY-dClosedLoop-1005, "Yes, approve E1–E6", quoted in `memory/builds/dClosedLoop/prompts/2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges.md`
- **Follow-through:** ask TOOL-dTendedCadence-26
- **Caused-by:** PLAY-dClosedLoop-1
- **Made-by:** owner
