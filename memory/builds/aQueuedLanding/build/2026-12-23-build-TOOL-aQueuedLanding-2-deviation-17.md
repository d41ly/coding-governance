# TOOL-aQueuedLanding-2 deviation 17 — the fix pass adds two functions, one constant and a bug class

**Serves:** deviation TOOL-aQueuedLanding-2

- **Departs from:** TOOL-aQueuedLanding-2@rev-1 [4. Design / Inventory]
- **Hand-off:** spec-to-code
- **Before:** the inventory names two functions and two constants, and the files-touched list holds six paths
- **After:** check_bar_judged, read_git_file and BAR_VERDICTS are added, and the commit also holds one class under memory/gotchas/ with its index, its claim in memory/map/features/memory-tree-hygiene.md, the regenerated map, and this unit's records and prompts
- **Cause:** review finding
- **Reason:** the whole-bar test needs a name of its own, the ledger and the run record share one reader, and the review asks for the class, which the commit hook refuses unclaimed
- **Evidence:** memory/gotchas/one-row-of-a-partial-run-read-as-the-whole-run.md, tools/memory-tree/build_records.py#read_git_file
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aQueuedLanding under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aQueuedLanding-2
- **Made-by:** owner
- **Origin:** written
