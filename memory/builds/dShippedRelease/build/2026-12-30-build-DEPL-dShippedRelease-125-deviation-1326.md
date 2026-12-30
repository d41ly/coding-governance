# DEPL-dShippedRelease-125 deviation 1326 — the values of a settled choice that stand

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-125@rev-11` [2 S22, S23, S32]
- **Hand-off:** spec-to-code
- **Before:** A down first deploy halts under roll-forward too, a late commit carries the none trailer, and a policy that moved after not-placed is said and fired again.
- **After:** Each is SUPERSEDED and nothing was written: by DEPL-dShippedRelease-105, deviation 1040, by DEPL-dShippedRelease-92, deviation 917, and by DEPL-dShippedRelease-73, deviation 939, which reads the placement of the landed commit, so no later policy moves it.
- **Cause:** builder discovery
- **Reason:** Each unit decided after the finding, and its own cases hold what it decided.
- **Evidence:** `tools/loop/deploy_items.py#read_review_cause`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
