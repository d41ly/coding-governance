# TOOL-aQueuedLanding-1 deviation 19 — the ticket records the default branch's tip, and the breach report starts there

**Serves:** deviation TOOL-aQueuedLanding-1

- **Departs from:** TOOL-aQueuedLanding-1@rev-2 [4. Design / Data model, Where it is called]
- **Hand-off:** spec-to-code
- **Before:** the message is three lines, and `--land` names the commits after the first parent of its prepared merge where the state is `renewed`
- **After:** a fourth line, `base: <sha>`, holds the default branch's tip from the listing that read the ticket; a take writes it, a renewal keeps it, and `--land` names the commits after it, or none where the ticket holds no such line; the spec's two tests of the merge stay
- **Cause:** review finding
- **Reason:** `renewed` says the ticket is held now and not since when, so a build that had landed in its own turn was named as one that ignored the ticket; a ticket whose drop failed after a landing keeps its base, so until it expires the report can also list that landing's own commits
- **Evidence:** memory/builds/aQueuedLanding/reviews/2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1.md item M4, tools/push-main.sh#cmd_land
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-1
- **Made-by:** owner
- **Origin:** written
