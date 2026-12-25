# TOOL-dTimedGlance-1 deviation 4 — the bounded read sits under main's /proc listing, and the start-up helper is gone

**Serves:** deviation TOOL-dTimedGlance-1

- **Departs from:** `TOOL-dTimedGlance-1@rev-2` [2. Scope, S3 S4 S5 S6]
- **Hand-off:** spec-to-code
- **Before:** the tree walk, the group scan and the residue check each read `ps` through read_ps_table, scan_group tries a second form of `ps`, and resolve_procmon_scope reads `ps -W`
- **After:** the three read through read_process_rows, which lists /proc by builtins where it names groups and otherwise asks read_ps_table once for four columns, and the start-up lookup is main's builtin read of the winpid, so its helper and its two cases are gone and the block holds 21
- **Cause:** external
- **Reason:** TOOL-aLeashedReaper-1 landed on main first and took `ps` out of these reads on a host whose /proc names groups, leaving every other host an unbounded `ps`, which is what this unit bounds
- **Evidence:** `tools/run-gates/run-gates.sh#read_process_rows`
- **Risk:** additive
- **Approver:** author, the main loop of dTimedGlance at the merge of main under build.divergence proceed-recorded
- **Follow-through:** usage spec-to-code
- **Caused-by:** TOOL-aLeashedReaper-1
- **Made-by:** owner
- **Origin:** written
