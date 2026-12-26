# TOOL-aStraightErrand-1 deviation 16 — the map render also commits the map's README, and its default root is the map kit's

**Serves:** deviation TOOL-aStraightErrand-1

- **Departs from:** TOOL-aStraightErrand-1@rev-2 [3. Non-goals (OUT)]
- **Hand-off:** spec-to-code
- **Before:** rendering the codebase map is the commit hook's; deviation 13 has the command stage the generated folder alone, under a MAP_ROOT that defaults to the memory root's map folder
- **After:** the command stages the map's README beside the generated folder where gen_map.py prints that it wrote it, never one written by hand, and takes memory/map where .codebase-map.conf names no MAP_ROOT
- **Cause:** review finding
- **Reason:** findings M1 and M3 of the closing review's round 2: the commit held a stale map README, and with another MEMORY_ROOT and no MAP_ROOT the render was skipped under a false note
- **Evidence:** tools/roles/close_pass.py#run_pass; tools/roles/render_agents.py#check_close_kits_arm
- **Risk:** additive
- **Approver:** author, the gov-builder pass of aStraightErrand under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aStraightErrand-1
- **Made-by:** lease-aStraightErrand
- **Origin:** written
