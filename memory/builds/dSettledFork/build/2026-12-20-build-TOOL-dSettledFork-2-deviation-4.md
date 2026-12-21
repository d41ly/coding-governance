# TOOL-dSettledFork-2 deviation 4 — the decisions row and the line rows are left to the main loop

**Serves:** deviation TOOL-dSettledFork-2

- **Departs from:** `TOOL-dSettledFork-2@rev-2` [4. Design, Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files-touched list names `memory/DECISIONS.md`, one row for this unit, and `memory/project/shell-role.txt`
- **After:** neither file is written by the pass: the declared write set holds neither, and both are shared records the main loop writes
- **Cause:** builder discovery
- **Reason:** The dispatch left both out, and no criterion reads either. The row superseding the two owner-ruled rows of the close-decision table and the widened lines of the driver and its suites are owed by the main loop.
- **Evidence:** `memory/builds/dSettledFork/spec/2026-12-20-spec-TOOL-dSettledFork-2.md#files-touched-estimate`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dSettledFork under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dSettledFork-2
- **Made-by:** lease-dSettledFork
- **Origin:** written
