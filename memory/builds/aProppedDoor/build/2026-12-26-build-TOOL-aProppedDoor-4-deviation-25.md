# TOOL-aProppedDoor-4 deviation 25 — a task that needs no build no longer stops in any project

**Serves:** deviation TOOL-aProppedDoor-4

- **Departs from:** `TOOL-aProppedDoor-4@rev-1` [§4 Step 5]
- **Hand-off:** spec-to-code
- **Before:** An adopter with a blank conf is on the second row, so nothing changes for him.
- **After:** the stop for a go stays there for every task that needs a build, and a task that needs none goes on at once there as everywhere.
- **Cause:** builder discovery
- **Reason:** the table is read only for a task that needs a build, and the sentence before it lets every other task go on, so the two sentences of the section do not both hold for that adopter.
- **Evidence:** `skills/session-kickoff/SKILL.md#step-5--ready-card-append-it-then-open-the-run`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-4
- **Made-by:** lease-aProppedDoor
- **Origin:** written
