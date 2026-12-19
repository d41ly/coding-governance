# TOOL-dFreeFlow-15 deviation 14 — the codebase map's symbols.json lists the three new functions, a path the files-touched list omits

**Serves:** deviation TOOL-dFreeFlow-15

- **Departs from:** `TOOL-dFreeFlow-15@rev-1` [Files touched]
- **Hand-off:** spec-to-code
- **Before:** §4 Files touched lists the playbook kit's four modules, its README, help/tags.md and memory/project/positional-refs.txt, and no generated artifact of the codebase map.
- **After:** the pass also commits `memory/map/generated/symbols.json`, re-rendered by `python tools/codebase-map/gen_map.py --write`: `derive_handed_lines`, `read_handed_lines` and `load_roles_lib` added; no other artifact moved.
- **Cause:** builder discovery
- **Reason:** the leg `codebase-map coverage + freshness` reds a stale `symbols.json` in the pre-commit hook, so the commit adding S1's, S2's and S3's functions cannot land without the re-render, as TOOL-dFreeFlow-13's deviation 6 found for its own functions.
- **Evidence:** after the code change `gen_map.py --write` rewrote only `memory/map/generated/symbols.json` in content, its diff the three function rows named above, 15 lines added and none removed (DERIVED: `git diff --stat` over the pass's working tree).
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-15
- **Made-by:** lease-dFreeFlow
