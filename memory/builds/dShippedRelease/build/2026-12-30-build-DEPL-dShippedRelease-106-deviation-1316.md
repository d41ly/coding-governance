# DEPL-dShippedRelease-106 deviation 1316 — a stalled review waits on no ref, and its answers run nothing

**Serves:** deviation DEPL-dShippedRelease-106

- **Departs from:** `DEPL-dShippedRelease-106@rev-13` [2 S49, 6 AC26]
- **Hand-off:** spec-to-code
- **Before:** A wait kind with the deadline `flow.wait-ceiling` raises one item with two options.
- **After:** The wait is timed, `on` `-`, and the disposal closes it. Its outcome is `review-ceiling`. The item's note names the command of each answer: `--deploy review <slug> <sha> --refire`, which fires only a pending review, and `dispose-with-reason`, DEPL-dShippedRelease-130's. A wait that was raised is not declared again.
- **Cause:** builder discovery
- **Reason:** Any field of the landing record moves its ref, so a wait on it would wake for another reason and start its clock anew.
- **Evidence:** `tools/loop/deploy_items.py#write_review_wait`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-106
- **Made-by:** lease-dShippedRelease
- **Origin:** written
