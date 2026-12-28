# DEPL-dShippedRelease-135 deviation 1057 — the harness's key does name the range a return reviewed, and this unit leaves it unread

**Serves:** deviation DEPL-dShippedRelease-135

- **Departs from:** `DEPL-dShippedRelease-135@rev-4` [3 third bullet, 4 key row, 5 security]
- **Hand-off:** spec-to-code
- **Before:** The spec says that the harness carries no key which binds a return to a landing.
- **After:** Nothing reads the key here. The program, the README and the help page state the limit: the clean return of an earlier landing passes.
- **Cause:** builder discovery
- **Reason:** The key opens with the kind, the round and both ends of the range, so the claim is false. The read of it is the scope of DEPL-dShippedRelease-142, which restates these three places.
- **Evidence:** `tools/workflows/tier2-review.js#deriveReviewKey`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-135
- **Made-by:** lease-dShippedRelease
- **Origin:** written
