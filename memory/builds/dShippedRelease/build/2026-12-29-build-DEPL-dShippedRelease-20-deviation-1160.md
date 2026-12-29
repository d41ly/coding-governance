# DEPL-dShippedRelease-20 deviation 1160 — the checker's grade of one tree is a function of its own

**Serves:** deviation DEPL-dShippedRelease-20

- **Departs from:** `DEPL-dShippedRelease-20@rev-4` [2 Scope S4]
- **Hand-off:** spec-to-code
- **Before:** main runs the grader before its two early returns.
- **After:** main keeps the fixture arms and the argument, and check_tree grades the tree. The orders arms call it whole, so each reads the exit status too.
- **Cause:** builder discovery
- **Reason:** An arm inside main's own call could not run main again, and the place beside the early returns is what has to be seen.
- **Evidence:** `tools/run-gates/check-receipt.py#check_tree`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-20
- **Made-by:** lease-dShippedRelease
- **Origin:** written
