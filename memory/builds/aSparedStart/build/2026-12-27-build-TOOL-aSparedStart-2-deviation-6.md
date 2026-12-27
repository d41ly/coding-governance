# TOOL-aSparedStart-2 deviation 6 — a read that gave a sound value leaves no started item

**Serves:** deviation TOOL-aSparedStart-2

- **Departs from:** `TOOL-aSparedStart-2@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** §4 says that nothing removes the started item, and that it stands with its silence where the kept item cannot be written after a whole read
- **After:** writeGrammarItem returns whether it wrote, and after a sound value that was not kept, with no key, a moved key or a failed rename, readGrammar removes the file; a refused or absent read keeps its started item as before
- **Cause:** builder discovery
- **Reason:** finding M1 of the build's round 1 diff review: one failed configuration listing or one failed rename silenced the worktree's pushes for the whole hold although the policy had answered
- **Evidence:** tools/hooks/annotations-read.js#readGrammar
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aSparedStart under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSparedStart-2
- **Made-by:** lease-aSparedStart
- **Origin:** written
