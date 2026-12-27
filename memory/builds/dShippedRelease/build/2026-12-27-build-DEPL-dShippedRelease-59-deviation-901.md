# DEPL-dShippedRelease-59 deviation 901 — the ask that enqueues is documented, so the write set holds two pages more

**Serves:** deviation DEPL-dShippedRelease-59

- **Departs from:** `DEPL-dShippedRelease-59@rev-5` [4, Files touched, and 5]
- **Hand-off:** spec-to-code
- **Before:** The files are `deploy_items.py`, `unattended.sh` and `deploy_fixture.py`, and no surface a reader of `help/` meets changes.
- **After:** `help/loop.md` says that asking puts a build in the queue and that records land out of order, and the loop kit `README.md` states both rules and the verb `records-landing`.
- **Cause:** builder discovery
- **Reason:** `help/loop.md` tells a person to run `admit`, which S2 makes a write, and it said that a build outside the queue lands when nobody waits.
- **Evidence:** `tools/loop/deploy_items.py#check_landing_admitted`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-59
- **Made-by:** lease-dShippedRelease
- **Origin:** written
