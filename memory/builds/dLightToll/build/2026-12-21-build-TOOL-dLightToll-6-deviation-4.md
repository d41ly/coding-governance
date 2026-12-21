# TOOL-dLightToll-6 deviation 4 — the kept grammar answer moves from the common dir's annotations folder to its gov folder

**Serves:** deviation TOOL-dLightToll-6

- **Departs from:** `TOOL-dLightToll-6@rev-2` [4. Design, The file]
- **Hand-off:** spec-revised
- **Before:** the hook keeps its grammar answer at `<git-common-dir>/annotations/grammar-<id>.json`
- **After:** the hook keeps it at `<git-common-dir>/gov/annotations-grammar-<id>.json`, a home the gov-index kind registers on every branch, so a kept answer adds no top-level entry to the shared common dir; spec rev-3 at 3cf28eb21b, built at 972208f67a
- **Cause:** external
- **Reason:** the sibling session dFreeFlow reported dGradedGrowth's record-kinds red on the kept file: the common dir is shared by every worktree, and a branch whose own registry lacks this build's `annotations/*` home reds on it; the fix record `2026-12-21-prompt-TOOL-dLightToll-6-fix` names the move
- **Evidence:** `memory/builds/dLightToll/prompts/2026-12-21-prompt-TOOL-dLightToll-6-fix.md`, `tools/memory-tree/record-kinds.toml`
- **Risk:** additive
- **Approver:** author, the main loop of dLightToll under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLightToll-6
- **Made-by:** owner
- **Origin:** written
