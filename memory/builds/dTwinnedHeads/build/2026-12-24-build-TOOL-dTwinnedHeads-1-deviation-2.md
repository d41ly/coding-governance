# TOOL-dTwinnedHeads-1 deviation 2 — Files touched omits the codebase map's symbol table, which gains the two new functions

**Serves:** deviation TOOL-dTwinnedHeads-1

- **Departs from:** `TOOL-dTwinnedHeads-1@rev-2` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists no generated map file, though S1 and S6 each add a named function.
- **After:** the pass also regenerates `memory/map/generated/symbols.json` through `gen_map.py --write`, which adds the rows `check_brief_heads` and `check_brief_heads_arm` and nothing else.
- **Cause:** builder discovery
- **Reason:** the commit hook refuses a stale symbol table, so no commit adding a function lands without it.
- **Evidence:** tools/roles/check_roles.py#check_brief_heads
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dTwinnedHeads under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dTwinnedHeads-1
- **Made-by:** lease-dTwinnedHeads
- **Origin:** written
