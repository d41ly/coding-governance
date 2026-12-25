# TOOL-aProvenMerge-1 deviation 1 — the rule for a merge that names no build makes its reference merge with the landed attributes

**Serves:** deviation TOOL-aProvenMerge-1

- **Departs from:** TOOL-aProvenMerge-1@rev-1 [3. Non-goals (OUT)]
- **Hand-off:** spec-to-code
- **Before:** the unnamed-merge block of `resolve_commit_build` stays byte for byte, in the spec's non-goals and in the brief's
- **After:** its `git merge-tree` call takes `--attr-source` at the advertised tip, and nothing else in the block changes
- **Cause:** review finding
- **Reason:** without it, a build's own unlanded `merge=ours` line drops a landed edit from both the merge and the reference merge, and the same merge that the named rule refuses is credited under a subject naming nothing
- **Evidence:** memory/builds/aProvenMerge/reviews/2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1.md, H1; arm F7ab in memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-1-acceptance-ledger.md
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProvenMerge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProvenMerge-1
- **Made-by:** owner
- **Origin:** written
