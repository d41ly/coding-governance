# DEPL-dShippedRelease-125 deviation 1330 — which landing the late route reads

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-125@rev-11` [2 S35, 6 AC9, AC25]
- **Hand-off:** spec-to-code
- **Before:** `late-records` takes a SHA, which the driver passes, and reads the region there.
- **After:** SUPERSEDED by DEPL-dShippedRelease-94, deviation 930: the lander and the close both read the newest landing of the build, so the two processes read one input. No flag is added, and `carry-forward` takes a SHA since DEPL-dShippedRelease-69. The dead read of S18 is built: exit 2, and the close holds on `dead probe`.
- **Cause:** builder discovery
- **Reason:** The lease follows the newest landing, whichever one is closed.
- **Evidence:** `tools/loop/deploy_items.py#test_newest_carried`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
