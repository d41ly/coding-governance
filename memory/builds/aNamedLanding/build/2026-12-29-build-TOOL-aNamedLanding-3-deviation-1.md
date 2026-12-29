# TOOL-aNamedLanding-3 deviation 1 — the fixture's hook puts the git shim on PATH itself, then runs the copy

**Serves:** deviation TOOL-aNamedLanding-3

- **Departs from:** `TOOL-aNamedLanding-3@rev-2` [§6 the fixture, AC3, AC4, AC9]
- **Hand-off:** spec-to-code
- **Before:** `core.hooksPath` holds a copy of the hook, and a `git` shim on `PATH` logs the arguments of its calls
- **After:** `core.hooksPath` holds a two-line hook that puts the shim first on `PATH` and then runs the copy with the same arguments and stdin; the pushes stay real pushes
- **Cause:** builder discovery
- **Reason:** git runs a hook with its own directories first on `PATH`, so a shim set outside the push never sees a call of the hook, and a count of no `ls-remote` would pass by finding nothing
- **Evidence:** a push under an outer shim over a plain copy of the hook logs the push itself and no call of the hook; the arm in `.githooks/pre-push.test.sh` counts one question where the file differs
- **Risk:** additive
- **Approver:** author, the gov-builder pass of TOOL-aNamedLanding-3 under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aNamedLanding-3
- **Made-by:** owner
- **Origin:** written
