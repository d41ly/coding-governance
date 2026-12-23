# TOOL-aKindredCheckout-1 deviation 1 — git's relative common dir is resolved from the real path of dir, not from dir as it is spelled

**Serves:** deviation TOOL-aKindredCheckout-1

- **Departs from:** `TOOL-aKindredCheckout-1@rev-1` [§4 The rule]
- **Hand-off:** spec-to-code
- **Before:** `common` is the real path of git's second line resolved against `dir`, and the case `mirror-linked-worktree` makes four reads.
- **After:** `common` is the real path of git's second line resolved against the real path of `dir`, and the case makes a fifth read, of a link outside the scratch repository to its kit directory, which must be fresh.
- **Cause:** review finding
- **Reason:** git prints that line relative to the real directory, so where `dir` is a link to a subdirectory the climb from the link's own place misses the repository, and the reader threw a raw ENOENT where the reader at BASE answered.
- **Evidence:** M1 of `memory/builds/aKindredCheckout/reviews/2026-12-23-review-TOOL-aKindredCheckout-1-closing-diff-round1.md`; `tools/policy/policy-mirror.js#readCheckout`; the case on the reader of ea90c633, 117 assertions, the added read alone WRONG with `ENOENT`, and 0 wrong after the change.
- **Risk:** additive
- **Approver:** author, the gov-builder fix pass, under `build.divergence` `proceed-recorded`, from the fix brief `memory/builds/aKindredCheckout/prompts/2026-12-23-prompt-TOOL-aKindredCheckout-1-fix-brief.md`
- **Follow-through:** usage closing-review-fix
- **Caused-by:** TOOL-aKindredCheckout-1
- **Made-by:** owner
- **Origin:** written
