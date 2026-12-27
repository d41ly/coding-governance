# DEPL-aFittedClock-3 deviation 1 — the pass also commits the codebase map's symbol file

**Serves:** deviation DEPL-aFittedClock-3

- **Departs from:** DEPL-aFittedClock-3@rev-2 [§4 Files touched]
- **Hand-off:** spec-to-code
- **Before:** the files touched are the deployer engine and its selftest.
- **After:** memory/map/generated/symbols.json is committed too, as gen_map.py --write renders it.
- **Cause:** builder discovery
- **Reason:** the change adds two functions to tracked programs, and the pre-commit hook refuses a commit whose symbol file does not list them.
- **Evidence:** the render changed that file and no other generated file, and deviation 1 of TOOL-aFittedClock-1 records the hook's refusal for the same cause.
- **Risk:** additive
- **Approver:** author, the gov-builder pass of DEPL-aFittedClock-3 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-aFittedClock-3
- **Made-by:** owner
- **Origin:** written
