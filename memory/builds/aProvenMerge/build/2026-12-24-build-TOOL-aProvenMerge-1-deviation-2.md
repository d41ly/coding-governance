# TOOL-aProvenMerge-1 deviation 2 — the named check makes its reference merge with the landed attributes

**Serves:** deviation TOOL-aProvenMerge-1

- **Departs from:** TOOL-aProvenMerge-1@rev-1 [4. Design / The code]
- **Hand-off:** spec-to-code
- **Before:** the code block calls `git merge-tree` with no attribute source, so it reads the worktree's `.gitattributes`
- **After:** the call takes `--attr-source` at the advertised tip, so a git without that option refuses every credited merge
- **Cause:** review finding
- **Reason:** the spec's own sentence, that a build cannot widen its allowance in the landing that uses it, was false for a file the tip also changed
- **Evidence:** memory/builds/aProvenMerge/reviews/2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1.md, H1; arm F7aa in memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-1-acceptance-ledger.md
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProvenMerge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProvenMerge-1
- **Made-by:** owner
- **Origin:** written
