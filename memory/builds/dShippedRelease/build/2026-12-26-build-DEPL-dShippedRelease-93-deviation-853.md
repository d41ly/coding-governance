# DEPL-dShippedRelease-93 deviation 853 — the hand-over is the driver's own lease release, so the two-runs case is observed in this pass

**Serves:** deviation DEPL-dShippedRelease-93

- **Departs from:** `DEPL-dShippedRelease-93@rev-3` [6, AC2]
- **Hand-off:** spec-to-code
- **Before:** AC2's fixture line leaves the hand-over to DEPL-dShippedRelease-69, a later unit, and the observation of the case to the close.
- **After:** `engine-two-runs-queue` hands the build lease over with the driver's `--lease release build` and takes it with `--lease acquire build` on a second clone and session, so the case runs whole here.
- **Cause:** builder discovery
- **Reason:** The write DEPL-dShippedRelease-69 S2 makes is that same release with no `--as`, which the driver holds already. The case does not see the unlease verb that will call it, which is that unit's to observe.
- **Evidence:** `tools/loop/deploy_fixture.py#check_two_runs`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-93
- **Made-by:** lease-dShippedRelease
- **Origin:** written
