# DEPL-dShippedRelease-133 deviation 1052 — dispose-landing had a --root already, which named the tree it works on

**Serves:** deviation DEPL-dShippedRelease-133

- **Departs from:** `DEPL-dShippedRelease-133@rev-4` [2 S2]
- **Hand-off:** spec-to-code
- **Before:** S2 and the Inventory of section 4 mint --root as a new flag of dispose-landing.
- **After:** The flag stood there and named the tree the verb works on. As S2 states it, it names the tree the review ran in, and the verb works on the git toplevel of the working directory. The fixture's run_verb calls this one verb from inside the clone.
- **Cause:** builder discovery
- **Reason:** One flag cannot name both trees, and S2 says which one it names. What the flag meant before is gone. The verb is not on the default branch yet, and no caller but the fixture passed the flag to it.
- **Evidence:** `tools/loop/deploy_items.py#run_review_disposal`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-133
- **Made-by:** lease-dShippedRelease
- **Origin:** written
