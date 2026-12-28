# DEPL-dShippedRelease-118 deviation 1023 — the case is a second name of engine-walk, over a landing planted there

**Serves:** deviation DEPL-dShippedRelease-118

- **Departs from:** `DEPL-dShippedRelease-118@rev-4` [6]
- **Hand-off:** spec-to-code
- **Before:** AC3 runs --case review-unadjudicated, and AC1 reads the log of an intake stub.
- **After:** That name runs engine-walk, which plants a landing with its review pending and holds the refusals, the held close and a sound report disposed. That nothing was filed is read off the request files of the clone, since the case drives the real intake.
- **Cause:** builder discovery
- **Reason:** A case of its own would cost every full bar another world, and core-routes and engine-two-runs-queue are near their bound.
- **Evidence:** `tools/loop/deploy_fixture.py#check_review_unjudged`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-118
- **Made-by:** lease-dShippedRelease
- **Origin:** written
