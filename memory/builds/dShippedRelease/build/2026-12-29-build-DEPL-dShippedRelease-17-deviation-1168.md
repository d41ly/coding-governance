# DEPL-dShippedRelease-17 deviation 1168 — the owner's run reads no command from the receipt, leaves its output to the terminal, and asks a step's own check

**Serves:** deviation DEPL-dShippedRelease-17

- **Departs from:** `DEPL-dShippedRelease-17@rev-7` [2 Scope S5]
- **Hand-off:** spec-to-code
- **Before:** attend runs a step's up, or a row's argv, through run_target_argv, whose output is captured, and records it where that exits 0.
- **After:** The command of each row is gov's own for the id it holds, and a row whose id or file gov would not have written is named, left alone and exits 1. run_target_argv captures nothing for attend. A step's own check is asked before its command, which passes one already done, and after it, and its writes are staged as the walk stages them.
- **Cause:** builder discovery
- **Reason:** A person can edit the receipt. Codex opens a screen and a ruling reads the terminal, so a captured run could do neither. The step's up of S6 exits non-zero always, so without the first question a tree that has moved could never go past it.
- **Evidence:** `tools/govkit/kit_walk.py#read_attended_rows`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-17
- **Made-by:** lease-dShippedRelease
- **Origin:** written
