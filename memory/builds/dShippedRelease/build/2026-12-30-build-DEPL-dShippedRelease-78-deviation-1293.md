# DEPL-dShippedRelease-78 deviation 1293 — the self-test of the Deploy items runs its plants side by side

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S12, 6 AC7]
- **Hand-off:** spec-to-code
- **Before:** The case `items-selftest` starts the program inside the case bound and the leg's ceiling.
- **After:** The case does. The program's own `--selftest` now runs each distinct plant once, in a process of its own, a few at a time.
- **Cause:** builder discovery
- **Reason:** One after another the plants outlast the bound: single ones were timed in this pass and their sum is past it. The whole run was not made here, since no suite is run in a pass, so its time and the leg's are owed.
- **Evidence:** `tools/loop/deploy_items.py#run_plants`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
