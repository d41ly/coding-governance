# TOOL-aCountedHours-33 deviation 20 — the parenthesis rule refuses one more kind of search, and the lists name it

**Serves:** deviation TOOL-aCountedHours-33

- **Departs from:** `TOOL-aCountedHours-33@rev-1` [4. Design / What still escapes, and what is refused in error]
- **Hand-off:** spec-to-code
- **Before:** three false refusals are added, and none of them comes from the rule that joins the words of a PowerShell parenthesis to the command before it
- **After:** the header and the README list a fourth: the quoted words of another command in the parentheses after a runner, or in those of an if or an assignment whose first command is a runner
- **Cause:** builder discovery
- **Reason:** the rule takes every word up to the matching parenthesis, so a search beside a runner in there is read as its argument; a test for reserved words before the parenthesis would cure only half of it, and no row of the spec would hold that branch
- **Evidence:** tools/hooks/scratch-guard.js#scanCommandHeads
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aCountedHours under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aCountedHours-33
- **Made-by:** lease-aCountedHours
- **Origin:** written
