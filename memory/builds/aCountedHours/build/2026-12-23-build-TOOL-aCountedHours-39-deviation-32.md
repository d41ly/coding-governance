# TOOL-aCountedHours-39 deviation 32 — the row of AC2 for a third unit's open pass needs the first unit closed

**Serves:** deviation TOOL-aCountedHours-39

- **Departs from:** TOOL-aCountedHours-39@rev-1 [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** the row expects held: to name the second unit while the first is READY and one lane is left
- **After:** the arm closes the first unit; with it READY the line names it into the last lane and the walk ends, so held: is left out
- **Cause:** builder discovery
- **Reason:** section 4 ends the walk when the lanes are full, and a unit past that point was not kept out by anything the line tests
- **Evidence:** tools/unattended/unattended.test.sh
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-39
- **Made-by:** lease-aCountedHours
- **Origin:** written
