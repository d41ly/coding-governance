# TOOL-aCountedHours-29 deviation 13 — the commit holds records the files-touched list leaves out

**Serves:** deviation TOOL-aCountedHours-29

- **Departs from:** `TOOL-aCountedHours-29@rev-1` [4. Design / Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** the list ends at memory/map/generated/symbols.json and names no record
- **After:** the commit also holds this unit's ledger, its deviation records, its spec's status header and each generated index the pre-commit hook asks for
- **Cause:** builder discovery
- **Reason:** the pass commit carries its own records, and the hook refuses a commit whose generated indexes are stale
- **Evidence:** memory/builds/aCountedHours/README.md
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-29
- **Made-by:** lease-aCountedHours
- **Origin:** written
