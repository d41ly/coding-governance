# DEPL-dShippedRelease-144 deviation 1365 — a landing record whose units or builds do not name one is refused at its read

**Serves:** deviation DEPL-dShippedRelease-144

- **Departs from:** `DEPL-dShippedRelease-144@rev-7` [2 S9]
- **Hand-off:** spec-to-code
- **Before:** The owner's verb refuses, exit 2, a landing record whose units hold no id, in the line names no unit a review could serve.
- **After:** The one reader of a landing record refuses it for every verb, so the owner's verb prints landing, the sha and refused, then those words, exit 1. The verb's own refusal at exit 2 still stands behind it. A build that is no build folder's name is refused the same way.
- **Cause:** builder discovery
- **Reason:** The closing review's M1: a path is made of both fields and any push grant can write them, so they are judged once, where the record is read.
- **Evidence:** `tools/loop/deploy_items.py#check_landing_body`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-144
- **Made-by:** lease-dShippedRelease
- **Origin:** written
