# TOOL-dMendedShelf-5 deviation 30 — the docstring S3 and AC3 name is the new program's

**Serves:** deviation TOOL-dMendedShelf-5

- **Departs from:** `TOOL-dMendedShelf-5@rev-2` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** S3 and AC3 read the up paragraph of the docstring of tools/govkit/steps/conf_pins_to_ledger.py by grep -n directory
- **After:** the up paragraph naming the directory the up creates and the down leaves is the docstring of tools/govkit/steps/conf_pins_home_dir.py; the frozen program keeps its BASE docstring
- **Cause:** builder discovery
- **Reason:** the frozen program cannot take a docstring edit, since step-rows-frozen compares its whole blob
- **Evidence:** tools/govkit/steps/conf_pins_home_dir.py#cmd_up
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dMendedShelf under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dMendedShelf-5
- **Made-by:** lease-dMendedShelf
- **Origin:** written
