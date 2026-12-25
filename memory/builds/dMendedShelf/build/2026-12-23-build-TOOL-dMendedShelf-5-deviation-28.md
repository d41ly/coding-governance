# TOOL-dMendedShelf-5 deviation 28 — the fix ships as successor steps over a new program, the landed program restored

**Serves:** deviation TOOL-dMendedShelf-5

- **Departs from:** `TOOL-dMendedShelf-5@rev-2` [2. Scope (IN)]
- **Hand-off:** spec-to-code
- **Before:** S1 and section 4 put one mkdir inside tools/govkit/steps/conf_pins_to_ledger.py#cmd_up, and Files touched lists that program and govkit.py
- **After:** conf_pins_to_ledger.py restored to blob 3f2c3ea1; new tools/govkit/steps/conf_pins_home_dir.py makes the directory then runs that up; the three counted pins retired in tools/govkit/registry.toml to -2 rows in the memory-tree and codebase-map descriptors; a STEP_RUN_EXEMPT row in tools/govkit/selftest.py; a memory-tree README sentence
- **Cause:** builder discovery
- **Reason:** the close bar reds step-rows-frozen on the edited program, which seven landed rows name, and a landed step program is frozen (principle.p38), so the correction ships as new steps; a new step orders after the landed rows, so only a successor that retires the landed counted rows reaches the walk before its refusal
- **Evidence:** tools/govkit/upgrade_steps.py#check_frozen
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-5
- **Made-by:** lease-dMendedShelf
- **Origin:** written
