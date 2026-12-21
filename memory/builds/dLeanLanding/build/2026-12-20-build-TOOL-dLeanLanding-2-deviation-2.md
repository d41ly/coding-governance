# TOOL-dLeanLanding-2 deviation 2 — the lazy import of the deviation join sits in check_deviation_join, not in main

**Serves:** deviation TOOL-dLeanLanding-2

- **Departs from:** `TOOL-dLeanLanding-2@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** The bound is imported from the deviation join at call time, as `main` already imports that module lazily.
- **After:** read_newest_units imports deviation_join at call time, as check_deviation_join and run_selftest do; main itself holds no import of it.
- **Cause:** builder discovery
- **Reason:** The precedent the spec cites is one call deeper: main reaches the lazy import only through check_routed_commits. The built import follows the precedent, so only the citation differs.
- **Evidence:** `tools/memory-tree/routed_commits.py#check_deviation_join`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-2
- **Made-by:** lease-dLeanLanding
- **Origin:** written
