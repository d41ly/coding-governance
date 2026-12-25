# TOOL-aCountedHours-26 deviation 6 — the commit holds a mirror and records the files-touched list leaves out

**Serves:** deviation TOOL-aCountedHours-26

- **Departs from:** `TOOL-aCountedHours-26@rev-1` [4. Design / Files touched (estimate)]
- **Hand-off:** spec-to-code
- **Before:** the list ends at memory/map/generated/symbols.json and names neither .claude/hook-packs.json nor a record
- **After:** the commit also holds .claude/hook-packs.json, which mirrors the fragment's refusal rows, this unit's ledger, its deviation records, its spec's status header and each generated index the pre-commit hook asks for
- **Cause:** builder discovery
- **Reason:** settings-merge.py writes the fragment's new row into the pack table, and the hook refuses a commit whose generated indexes are stale
- **Evidence:** .claude/hook-packs.json
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-26
- **Made-by:** lease-aCountedHours
- **Origin:** written
