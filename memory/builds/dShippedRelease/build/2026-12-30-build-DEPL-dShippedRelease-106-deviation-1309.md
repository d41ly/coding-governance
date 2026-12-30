# DEPL-dShippedRelease-106 deviation 1309 — the self-test has a leg of its own, and the case of the Deploy cases that ran it is gone

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S15, S45, 6 AC7]
- **Hand-off:** spec-to-code
- **Before:** A leg `deploy items selftest` is added.
- **After:** It is, and the case `items-selftest` that DEPL-dShippedRelease-78 put into `deploy_fixture.py` goes, since a bar would pay for the plants twice. `check-wired` runs in the self-test over this tree, and the plant `wired-row-cut` is its failing case. The ceiling is that of `deploy items`: no whole reading exists.
- **Cause:** builder discovery
- **Reason:** Two later units read the leg's row by its name, and the plants outlast their bound inside another case.
- **Evidence:** `tools/loop/deploy_items.py#run_selftest`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
