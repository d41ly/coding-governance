# TOOL-dOwnedPocket-1 deviation 1 — the rule lands in the one pass commit the dispatch orders, not after a plants-only commit

**Serves:** deviation TOOL-dOwnedPocket-1

- **Departs from:** TOOL-dOwnedPocket-1@rev-1 [4. Design / Rollout]
- **Hand-off:** spec-to-code
- **Before:** the first build pass commits the three plants and their table rows with check_pockets at BASE's body, the main loop observes pocket-foreign red at that commit, the next pass commits the rule, and AC5's seen-red line names those two commits
- **After:** one pass commit holds the plants, the table rows and the rule; pocket-foreign, pocket-owned and pocket-lingering were each run red against BASE's check_pockets in the working tree before the rule was written (pocket-foreign exit 1, record-kinds: RED pocket foreign), so AC1's red-at-BASE half is a working-tree observation and no commit holds the plants beside BASE's body for AC5's red sha
- **Cause:** external
- **Reason:** the builder dispatch (prompt 2026-12-22-prompt-TOOL-dOwnedPocket-1-8-builder.md) orders one commit holding rule D, both helpers and all three plants, and a builder amends nothing, so the spec's two-pass rollout cannot be followed in this dispatch
- **Evidence:** memory/builds/dOwnedPocket/prompts/2026-12-22-prompt-TOOL-dOwnedPocket-1-8-builder.md framing:no-stop; memory/builds/dOwnedPocket/spec/2026-12-22-spec-TOOL-dOwnedPocket-1.md@614b95f80037 section 4 Rollout, AC1, AC5
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dOwnedPocket under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dOwnedPocket-1
- **Made-by:** lease-dOwnedPocket
- **Origin:** written
