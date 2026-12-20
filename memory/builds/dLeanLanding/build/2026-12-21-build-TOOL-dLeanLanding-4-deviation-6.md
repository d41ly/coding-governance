# TOOL-dLeanLanding-4 deviation 6 — the new function moves the codebase map's generated symbols, which files touched does not list

**Serves:** deviation TOOL-dLeanLanding-4

- **Departs from:** `TOOL-dLeanLanding-4@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** Files touched lists the driver, its suite, its README, the verbs template, its render and the acceptance ledger.
- **After:** check_dod_items is a new shell function, so the codebase map's memory/map/generated/symbols.json moves; the pre-commit map freshness leg refused the pass commit without it, so this pass rendered it from its own tree with gen_map.py --write, and the main loop re-renders the map files when the passes merge. The pre-commit hook also rendered the build README's and this spec's generated regions.
- **Cause:** builder discovery
- **Reason:** The map lists the driver's functions, print_reap_targets among them, and the commit hook grades the map fresh against the staged tree.
- **Evidence:** `memory/map/generated/symbols.json#print_reap_targets`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dLeanLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dLeanLanding-4
- **Made-by:** lease-dLeanLanding
- **Origin:** written
