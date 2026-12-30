# DEPL-dShippedRelease-9 deviation 1280 — the heading's sentence says where the review harness lands, since its folder in gov is not its folder in a target

**Serves:** deviation DEPL-dShippedRelease-9

- **Departs from:** `DEPL-dShippedRelease-9@rev-6` [2 S3, 2 S7, 4 The table]
- **Hand-off:** spec-to-code
- **Before:** `{kit}` renders `<prefix>/<home>`, and the heading's sentence tells the two orders alone.
- **After:** It renders so. The same sentence adds that `govkit` installs `<prefix>/workflows/` as `<prefix>/review-harness/`. A `{kit}` of a kit with no folder of its own is a token the render refuses.
- **Cause:** builder discovery
- **Reason:** `target_context` resolves `{kit}` by the entry's id. That is one kit's only difference, and the row would else name a command an installed target does not have.
- **Evidence:** tools/govkit/upgrade_steps.py#target_context
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-9
- **Made-by:** lease-dShippedRelease
- **Origin:** written
