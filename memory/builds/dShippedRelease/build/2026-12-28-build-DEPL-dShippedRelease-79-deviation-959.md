# DEPL-dShippedRelease-79 deviation 959 — unfired is answered by check_landing_review, ahead of check_review_field

**Serves:** deviation DEPL-dShippedRelease-79

- **Departs from:** `DEPL-dShippedRelease-79@rev-3` [2 S3]
- **Hand-off:** spec-to-code
- **Before:** S3 says that `check_review_field` reads `unfired` outside its pass and forgery arms.
- **After:** `check_landing_review` holds on `unfired` and on `pending` by the word itself, before it asks `check_review_field`, which never sees either. That function answers `forged` for any value but a pass that stands. The close prints the line S3 states, and AC3 holds as written.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-60 built the hold by its word at 1b9d6c0c0b, before `check_review_field` existed, and one asker of that function is all there is. A second arm for the same word inside it would answer one question in two places.
- **Evidence:** `tools/loop/deploy_items.py#check_landing_review`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-79
- **Made-by:** lease-dShippedRelease
- **Origin:** written
