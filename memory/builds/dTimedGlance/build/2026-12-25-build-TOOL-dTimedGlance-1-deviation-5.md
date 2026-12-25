# TOOL-dTimedGlance-1 deviation 5 — the unit reopened at rev-4, the start-up lookup back under its function name

**Serves:** deviation TOOL-dTimedGlance-1

- **Departs from:** `TOOL-dTimedGlance-1@rev-3` [2. Scope, S6]
- **Hand-off:** spec-revised
- **Before:** the start-up lookup is main's inline block, and resolve_procmon_scope is gone
- **After:** resolve_procmon_scope holds main's lookup whole and the block calls it, and AC10 observes that what the runner does and prints is unchanged
- **Cause:** owner ruling
- **Reason:** the lander refuses a branch whose merge lost a definition, 09e0c227 had dropped this one, and the owner chose to reopen the unit and put it back
- **Evidence:** `tools/run-gates/run-gates.sh#resolve_procmon_scope`, and the owner's answer quoted in `memory/builds/dTimedGlance/prompts/2026-12-25-prompt-TOOL-dTimedGlance-1-restore.md`
- **Risk:** additive
- **Approver:** author, the main loop of dTimedGlance on the owner's answer quoted in the evidence, under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** 2026-12-25-prompt-TOOL-dTimedGlance-1-restore
- **Made-by:** owner
- **Origin:** written
