# TOOL-aProppedDoor-4 deviation 24 — the way into the prompt path schedules the idle-wake first

**Serves:** deviation TOOL-aProppedDoor-4

- **Departs from:** `TOOL-aProppedDoor-4@rev-1` [§4 Step 5]
- **Hand-off:** spec-to-code
- **Before:** Any other request takes the prompt path from its step 2, and ends in the opening.
- **After:** Step 5 goes through the unattended Skill, its idle-wake first and then the path from step 2, and the verbs guide says the same at the idle-wake. Step 1 of the path still owes the disposition of each brief item.
- **Cause:** builder discovery
- **Reason:** the opening refuses at check 8 without the id of that job, and a path joined at step 2 passes by both the section that schedules it and the step that writes the dispositions check 115 reads.
- **Evidence:** `tools/unattended/VERBS.template.md#before-any-path--the-idle-wake`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-4
- **Made-by:** lease-aProppedDoor
- **Origin:** written
