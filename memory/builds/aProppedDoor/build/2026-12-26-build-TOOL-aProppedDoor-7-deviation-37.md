# TOOL-aProppedDoor-7 deviation 37 — the Skill check fails where a Skill of an installed kit is not there, and runs when either Skill changes

**Serves:** deviation TOOL-aProppedDoor-7

- **Departs from:** `TOOL-aProppedDoor-7@rev-2` [§3]
- **Hand-off:** spec-to-code
- **Before:** the plant skill-answers compares the Skills it finds, passes over none, and its leg is guarded by eight kit folders.
- **After:** read_owed_skills asks which of the roles and the unattended kit is installed; each one installed owes its Skill, a missing one fails by name, and the passing line names those read. The guard of the leg runtime selftest gains the template of the /unattended Skill and .claude/skills/.
- **Cause:** builder discovery
- **Reason:** items 7 and 8 of round 2: a stray Skill home passed over nothing, and a change to the /unattended Skill alone started no leg that reads it.
- **Evidence:** tools/runtime/run.py#read_owed_skills
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
