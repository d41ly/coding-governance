# TOOL-aFittedClock-1 deviation 1 — the pass also commits the codebase map's symbol file

**Serves:** deviation TOOL-aFittedClock-1

- **Departs from:** TOOL-aFittedClock-1@rev-1 [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files touched are the two engines, the deployer's selftest, the help page and the settings file.
- **After:** memory/map/generated/symbols.json is committed too, as gen_map.py --write renders it.
- **Cause:** builder discovery
- **Reason:** the change adds functions and constants to tracked programs, and the pre-commit hook refuses a commit whose symbol file does not list them.
- **Evidence:** the first commit call was refused with STALE symbols.json, and the hook's own line names the render.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aFittedClock-1 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aFittedClock-1
- **Made-by:** owner
- **Origin:** written
