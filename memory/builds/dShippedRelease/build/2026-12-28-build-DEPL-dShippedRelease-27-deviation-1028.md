# DEPL-dShippedRelease-27 deviation 1028 — a landing whose own record names no earlier tip reads the graph's

**Serves:** deviation DEPL-dShippedRelease-27

- **Departs from:** `DEPL-dShippedRelease-27@rev-7` [2]
- **Hand-off:** spec-to-code
- **Before:** S1 takes the recorded prior tip as it is, and says that a derived one is the first parent of the landed commit and names too short a range.
- **After:** The recorded tip is used unless it holds the landed commit already, as a landing run again or from another clone records it. There, and with no record, the range starts where `derive_landing_prior_tip` says: the nearest merge that the lander prepared, so it can be too wide and never too short.
- **Cause:** builder discovery
- **Reason:** Another unit changed the derived tip after the spec was written, and a range from the landed commit to itself is empty, which the goal names as the defect.
- **Evidence:** `tools/loop/deploy_items.py#read_landing_prior`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-27
- **Made-by:** lease-dShippedRelease
- **Origin:** written
