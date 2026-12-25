# TOOL-aDatedDelegate-1 deviation 3 — the guard of the govkit selftest leg gains the gate alone, and the checker's row leaves it

**Serves:** deviation TOOL-aDatedDelegate-1

- **Departs from:** TOOL-aDatedDelegate-1@rev-2 [4]
- **Hand-off:** spec-to-code
- **Before:** section 4 of the spec, under Files touched, says that the guard of the `govkit selftest` leg gains the gate and the checker.
- **After:** the guard gains the gate alone. `tools/govkit/registry.toml` no longer names `tools/check-spec-tokens.py` in that guard, and `tools/gate-legs.json` is rendered from it.
- **Cause:** external
- **Reason:** an arm that TOOL-dFurnishedOrders-48 landed on origin/main plants the checker as the one descriptor the guard lacks, so the row the fix pass `a40611aaa1` added turned that arm red over the merge `6a77a7787b`. The arm of this unit asks only that the checker is a file and a word of the list. A change to the checker alone, its removal among them, no longer selects the leg.
- **Evidence:** `check_selftest_guard_inputs` of `tools/govkit/selftest.py`, called alone after the leg factory is loaded, printed one red line before the change, "the guard under a registry with one more entry names the one path it lacks", and none after it. `check_own_delegates` printed none either time.
- **Risk:** loosening
- **Approver:** owner, 2026-12-25, in answer to a question of the landing session, quoted in `memory/builds/aDatedDelegate/prompts/2026-12-25-prompt-TOOL-aDatedDelegate-1-fold.md`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aDatedDelegate-1
- **Made-by:** owner
- **Origin:** written
