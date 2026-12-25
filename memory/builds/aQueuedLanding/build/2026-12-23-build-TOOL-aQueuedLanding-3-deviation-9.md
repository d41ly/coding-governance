# TOOL-aQueuedLanding-3 deviation 9 — a merge is its first parent's only where its tree is git's own merge of two parents

**Serves:** deviation TOOL-aQueuedLanding-3

- **Departs from:** TOOL-aQueuedLanding-3@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** a merge of two parents or more, its first parent outside the advertised tip and every other parent an ancestor of it; a resolution that edits a file outside every build folder is not checked
- **After:** a merge of exactly two parents, the first outside the tip and the second an ancestor of it, whose tree equals the one `git merge-tree --write-tree` prints for them with exit 0; an octopus, a conflict, any other exit or another tree answers `unknown`; the landing page states four conditions where AC10 counts three
- **Cause:** review finding
- **Reason:** `git show` on a merge omits every path equal to one parent, so a merge that put another build's landed files back showed no folder and read as this build's
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md item H1, tools/push-main.sh#resolve_commit_build
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-3
- **Made-by:** owner
- **Origin:** written
