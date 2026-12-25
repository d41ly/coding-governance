# TOOL-aProvenMerge-1 deviation 3 — the list of differing paths names every submodule pointer

**Serves:** deviation TOOL-aProvenMerge-1

- **Departs from:** TOOL-aProvenMerge-1@rev-1 [4. Design / The code]
- **Hand-off:** spec-to-code
- **Before:** the code block lists paths with `git diff --no-renames --name-only`
- **After:** the call also takes `--ignore-submodules=none`
- **Cause:** review finding
- **Reason:** `ignore = all` in `.gitmodules`, or `diff.ignoreSubmodules`, left a moved pointer out of the list, and the merge was credited
- **Evidence:** memory/builds/aProvenMerge/reviews/2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1.md, M1; arm F7ac in memory/builds/aProvenMerge/build/2026-12-24-build-TOOL-aProvenMerge-1-1-acceptance-ledger.md
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProvenMerge under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProvenMerge-1
- **Made-by:** owner
- **Origin:** written
