# TOOL-dFreeFlow-4 deviation 5 — the codebase map's symbols.json is re-rendered for the three new functions, a path the files-touched list omits

**Serves:** deviation TOOL-dFreeFlow-4

- **Departs from:** `TOOL-dFreeFlow-4@rev-2` [Files touched]
- **Hand-off:** spec-to-code
- **Before:** §4 Files touched lists no generated file of the codebase map.
- **After:** the pass also commits `memory/map/generated/symbols.json`, re-rendered by `python tools/codebase-map/gen_map.py --write`, which adds rows for `read_handoff_mode`, `render_reference_line` and `render_route_line`; no other map file moves.
- **Cause:** builder discovery
- **Reason:** the pre-commit hook's codebase-map freshness check refuses a commit whose new symbols the map does not list.
- **Evidence:** the first commit attempt failed `test_generated_artifacts_are_fresh` with `STALE symbols.json — regen: python tools/codebase-map/gen_map.py --write`; the regen wrote four files of which only symbols.json differs, 25 lines added. (DERIVED: git diff --stat)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-4
- **Made-by:** lease-dFreeFlow
