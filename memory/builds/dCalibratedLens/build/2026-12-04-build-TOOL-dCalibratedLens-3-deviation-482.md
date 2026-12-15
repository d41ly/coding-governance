# TOOL-dCalibratedLens-3 deviation 482 — dCalibratedLens gains dShippedRelease as a parent (E1), at the owner's ruling

**Serves:** deviation TOOL-dCalibratedLens-3

- **Departs from:** dCalibratedLens [chain]
- **Hand-off:** design-revised
- **Before:** v2's `[chain]` row for dCalibratedLens names its parents as dTendedCadence, dFairHearing.
- **After:** the row adds dShippedRelease to its parents in v2's `[chain]` and in its README's `parents:`, so the waiting units re-cite the landing records and the `core` field to DEPL-dShippedRelease-1 and -13, and unit 11 builds its reader over -15's exit record.
- **Cause:** owner ruling
- **Reason:** E1 of the ask fold: units 3 and 11 read the landing records (DEPL-dShippedRelease-1), their `core` field (-13) and the release exit record (-15), which dShippedRelease specs and dCalibratedLens has no path to. Without the edge, dCalibratedLens would build a second copy of a deliverable its sibling already specs, and two builds would write one surface.
- **Evidence:** the held-edges table and its measured cost in `memory/builds/dClosedLoop/build/2026-12-04-build-PLAY-dClosedLoop-1-askfold.md`: the two-node makespan stays at 98 units (DERIVED: the schedule script over a probe of v2 with each edge).
- **Risk:** additive
- **Approver:** owner, decision PLAY-dClosedLoop-1005, "Yes, approve E1–E6", quoted in `memory/builds/dClosedLoop/prompts/2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges.md`
- **Follow-through:** usage design-revised
- **Caused-by:** PLAY-dClosedLoop-1
- **Made-by:** owner
