# TOOL-aSparedStart-2 deviation 5 — the kept item is one file per worktree and environment

**Serves:** deviation TOOL-aSparedStart-2

- **Departs from:** `TOOL-aSparedStart-2@rev-1` [§4]
- **Hand-off:** spec-to-code
- **Before:** the Data model of §4 keeps one file per worktree, and its Alternatives reject a second file because a kept answer never has to outlive the start of the read that replaces it
- **After:** the id in the file name is the sha1 of the toplevel and of the filtered variables the key hashes, both read by readGrammarVars, so each environment of a worktree has a file of its own
- **Cause:** builder discovery
- **Reason:** finding M2 of the build's round 1 diff review: a call under another GOV_ value replaced a sound answer with its started item, and where its read was killed each alternating call paid the full budget again
- **Evidence:** tools/hooks/annotations-read.js#readGrammar
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aSparedStart under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSparedStart-2
- **Made-by:** lease-aSparedStart
- **Origin:** written
