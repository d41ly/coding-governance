# DEPL-dShippedRelease-73 deviation 942 — check_review_field takes the build and the commit its report is read in

**Serves:** deviation DEPL-dShippedRelease-73

- **Departs from:** `DEPL-dShippedRelease-73@rev-5` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** The function is check_review_field(sha, value, root).
- **After:** It is check_review_field(slug, sha, value, root, rev=None), and answers an empty string where the value stands, else forged.
- **Cause:** builder discovery
- **Reason:** The row test needs the build, and so does the folder a report's path has to sit in. The commit differs between the two askers of the term. The order of the arguments is the one of the terms beside it.
- **Evidence:** `tools/loop/deploy_items.py#check_review_field`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-73
- **Made-by:** lease-dShippedRelease
- **Origin:** written
