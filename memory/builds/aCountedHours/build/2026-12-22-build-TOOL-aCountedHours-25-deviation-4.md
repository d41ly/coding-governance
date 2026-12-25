# TOOL-aCountedHours-25 deviation 4 — the pass commit holds records and indexes the files-touched list leaves out

**Serves:** deviation TOOL-aCountedHours-25

- **Departs from:** `TOOL-aCountedHours-25@rev-1` [4. Design / Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** the list ends at memory/map/generated/symbols.json and names no record
- **After:** the commit also holds this unit's acceptance ledger, which AC9 needs, its deviation records, its spec's status header, and each generated index the pre-commit hook asks for
- **Cause:** builder discovery
- **Reason:** AC9 observes the acceptance ledger, and the hook refuses a commit whose generated indexes are stale
- **Evidence:** memory/builds/aCountedHours/README.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-25
- **Made-by:** lease-aCountedHours
- **Origin:** written
