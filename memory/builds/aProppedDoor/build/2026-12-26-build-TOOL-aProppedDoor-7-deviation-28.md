# TOOL-aProppedDoor-7 deviation 28 — the repair of the closing review's round 1 names every answer in both Skills, and a plant checks them

**Serves:** deviation TOOL-aProppedDoor-7

- **Departs from:** `TOOL-aProppedDoor-7@rev-2` [§3]
- **Hand-off:** spec-to-code
- **Before:** the text of the /build Skill is out of scope, since unit 4 edits that file, and section 6 declares one new arm, the plant session-drives
- **After:** step 5 of the /build Skill and step 7 of the /unattended Skill name each answer run_build prints and what to do on it, and the plant skill-answers of run.py compares those answers, read from the source of run_build, with both installed Skills
- **Cause:** builder discovery
- **Reason:** unit 4 edited the step and named none of the new answers, so an attended session was told to drive nothing where run.py had just named it the driver; the brief of the fix pass gives the repair of items 4 and 15 to this unit
- **Evidence:** `tools/runtime/run.py#run_plant_skill_answers`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-7
- **Made-by:** lease-aProppedDoor
- **Origin:** written
