# DEPL-dShippedRelease-72 deviation 840 — the help pages and the loop kit's README state the exits, and are not among the files touched

**Serves:** deviation DEPL-dShippedRelease-72

- **Departs from:** `DEPL-dShippedRelease-72@rev-3` [4, Files touched]
- **Hand-off:** spec-to-code
- **Before:** The files touched are the lander, its suite and `tools/loop/deploy_items.py`, and section 5 reads user docs as not needed, the lander's header stating the exits.
- **After:** `help/landing.md`, `help/loop.md` and `tools/loop/README.md` move too: the first says what stops a landing and with which exit, the others give `admit` its exit 4.
- **Cause:** builder discovery
- **Reason:** `help/landing.md` told the reader that a queue which does not answer is landed past, which this unit makes false.
- **Evidence:** `tools/push-main.sh#check_queue_admission`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-72
- **Made-by:** lease-dShippedRelease
- **Origin:** written
