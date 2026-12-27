# DEPL-dShippedRelease-73 deviation 939 — the placement of a landing's review is read of the landed commit, by the verb that records it and by the close

**Serves:** deviation DEPL-dShippedRelease-73

- **Departs from:** `DEPL-dShippedRelease-73@rev-5` [2 S1, 4]
- **Hand-off:** spec-to-code
- **Before:** S1 passes a not-placed value where unit 14 S1's row test, over read_breakpoints, still finds no row, and names no commit; that test reads today's policy and working tree.
- **After:** read_breakpoints takes a rev, at which the policy and the build's folder are read, and read_review_cause gives it the landed commit. run_deploy_review asks the same read, so the value recorded and the value derived again come from one answer.
- **Cause:** builder discovery
- **Reason:** Section 5 says the policy at the landing. Read of the tree as it is, a policy changed or a spec edited after the landing would turn an honest not-placed into forged. With the verb left on today's read the two could differ.
- **Evidence:** `tools/loop/deploy_items.py#read_review_cause`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-73
- **Made-by:** lease-dShippedRelease
- **Origin:** written
