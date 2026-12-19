# KICK-dReboundCard-2 deviation 3 — AC5's heading grep is observed at the staged blob, since a CRLF working copy defeats its end anchor

**Serves:** deviation KICK-dReboundCard-2

- **Departs from:** `KICK-dReboundCard-2@rev-1` [AC5]
- **Hand-off:** spec-to-code
- **Before:** AC5 runs git grep -n '^## Re-pointing a card to this tree$' -- skills/session-kickoff/RESUME.md over the working tree and expects one line.
- **After:** the pass observes that grep with --cached, over the staged LF blob, and the same grep with no end anchor over the working tree; the section is written as the spec names it.
- **Cause:** builder discovery
- **Reason:** with core.autocrlf true the working copy of RESUME.md holds CRLF, so a $-anchored git grep over the working tree misses every heading in the file, the existing ## Resume among them; the criterion's red would fire on this node with the section present.
- **Evidence:** the working copy counts 62 CRs in 62 lines; git grep -n -e '^## Re-pointing a card to this tree$' over it exits 1, and without the $ it prints line 23. (DERIVED from the builder's probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the build README's author-recorded value
- **Follow-through:** gap acceptance-line-endings
- **Caused-by:** KICK-dReboundCard-2
- **Made-by:** lease-dReboundCard
