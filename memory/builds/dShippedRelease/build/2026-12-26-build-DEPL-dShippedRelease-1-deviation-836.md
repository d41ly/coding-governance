# DEPL-dShippedRelease-1 deviation 836 — AC9 is read by parsing the manifest

**Serves:** deviation DEPL-dShippedRelease-1

- **Departs from:** `DEPL-dShippedRelease-1@rev-8` [6, AC9]
- **Hand-off:** spec-to-code
- **Before:** `git grep` for the fixture's name and its flag on one line of the manifest prints the argv.
- **After:** The row's argv is read by parsing `tools/gate-legs.json`, and it ends in the fixture and `--all`.
- **Cause:** builder discovery
- **Reason:** The factory renders an argv one element a line, so the one-line pattern matches no row, this leg's or any other's.
- **Evidence:** `tools/run-gates/leg_factory.py#run_write`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-1
- **Made-by:** lease-dShippedRelease
- **Origin:** written
