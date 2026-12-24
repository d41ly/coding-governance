# TOOL-aLighterUnit-4 deviation 16 — a direct spawn's prompt is cut after the records commit, and the Skill's step 5 closes the unit

**Serves:** deviation TOOL-aLighterUnit-4

- **Departs from:** `TOOL-aLighterUnit-3@rev-2` [§4]
- **Hand-off:** spec-to-code
- **Before:** the records commit holds the next unit's prompt files, step 5 of the build Skill covers the fold alone, and the spec writers' prompt names two cases of who commits
- **After:** the guide and the Skill say that a direct spawn's framed prompt is cut after that commit, step 5 orders CLOSED for the returned unit beside its fold, and the prompt names commitSpecs false as the third case
- **Cause:** builder discovery
- **Reason:** the closing review's M6 and L1, and the main loop's own finding: the commit re-renders the spec's record table, so the spawn guard refuses a frame cut before it
- **Evidence:** `tools/roles/SKILL.template.md`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aLighterUnit under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aLighterUnit-4
- **Made-by:** owner
- **Origin:** written
