# DEPL-dShippedRelease-144 deviation 1359 — a stub bash ahead on PATH stops the push hook of the case and none of its spawns

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-6` [2 S19 and 6 AC12]
- **Hand-off:** spec-to-code
- **Before:** With a stub `bash` first on PATH the case `engine-handover-no-release` prints the same line.
- **After:** It ends at the first push of its world, before the program under test runs: git starts the stub hook of that clone, whose first line asks `env` for bash. What is held is that no spawn of the fixture or of the program names bash bare, by the grep, and that `resolve_bash` answers the installed one with the stub ahead. The one line the grep found was the `run` of an adapter row, which nothing starts, and it is a tuple now.
- **Cause:** builder discovery
- **Reason:** A hook of git is started by git and by its own first line, which no resolver of a kit reaches.
- **Evidence:** `tools/loop/loop_witness.py#resolve_bash`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
