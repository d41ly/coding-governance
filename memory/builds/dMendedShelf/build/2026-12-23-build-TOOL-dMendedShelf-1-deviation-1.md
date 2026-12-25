# TOOL-dMendedShelf-1 deviation 1 — leak-rows.js drops the comment pass the walk now does

**Serves:** deviation TOOL-dMendedShelf-1

- **Departs from:** `TOOL-dMendedShelf-1@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** Files touched names scratch-guard.js, scratch-guard.test.sh, the hooks README and help/roles.md, and leaves leak-rows.js out while S4 removes the comment pass leak-rows.js says it copies
- **After:** tools/hooks/leak-rows.js#buildLeakView returns buildCommandView alone, its comment naming the walk, since its own copy of the removed comment pass had nothing left to blank
- **Cause:** builder discovery
- **Reason:** buildLeakView's comment called its comment regex scanCommandHeads' own expression; S4 deletes that expression, so the comment went false and the regex became a second pass over a view the walk already blanks, which the charter's yagni rule deletes rather than keeps
- **Evidence:** `tools/hooks/leak-rows.js#buildLeakView`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-1
- **Made-by:** lease-dMendedShelf
- **Origin:** written
