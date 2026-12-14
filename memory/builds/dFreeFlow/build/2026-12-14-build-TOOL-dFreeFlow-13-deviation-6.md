# TOOL-dFreeFlow-13 deviation 6 — the codebase map's symbols.json lists the two new functions and drops read_layer_tags, a path the files-touched list omits

**Serves:** deviation TOOL-dFreeFlow-13

- **Departs from:** `TOOL-dFreeFlow-13@rev-1` [Files touched]
- **Hand-off:** spec-to-code
- **Before:** §4 Files touched lists the roles kit's four files, its README, the unscanned-readers list and help/roles.md, and no generated artifact of the codebase map.
- **After:** the pass also commits `memory/map/generated/symbols.json`, re-rendered by `python tools/codebase-map/gen_map.py --write`: `read_register_field` and `render_policy_blocks` added, `read_layer_tags` removed; no other artifact moved.
- **Cause:** builder discovery
- **Reason:** the leg `codebase-map coverage + freshness` carries a `precommit` argv that the pre-commit hook runs, and its freshness assertion reds a stale `symbols.json`, so the commit adding S2's and S4's functions cannot land without the re-render.
- **Evidence:** after the code change `gen_map.py --write` rewrote only `memory/map/generated/symbols.json`, its diff the three function rows named above.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-13
- **Made-by:** lease-dFreeFlow
