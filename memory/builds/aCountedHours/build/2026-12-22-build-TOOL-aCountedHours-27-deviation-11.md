# TOOL-aCountedHours-27 deviation 11 — closing the last unit owes the build's open asks a KEEP row

**Serves:** deviation TOOL-aCountedHours-27

- **Departs from:** `TOOL-aCountedHours-27@rev-1` [4. Design / Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** the list does not name memory/builds/aCountedHours/BACKLOG.md
- **After:** the commit adds one KEEP row there for each of the 24 asks that derive OPEN, which changes no ask's status
- **Cause:** builder discovery
- **Reason:** this unit is the build's last open one, so its CLOSED header makes the build CLOSED, and the pre-commit hook's check 9 refuses a closed build whose open asks carry no KEEP row
- **Evidence:** memory/builds/aCountedHours/BACKLOG.md
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-27
- **Made-by:** lease-aCountedHours
- **Origin:** written
