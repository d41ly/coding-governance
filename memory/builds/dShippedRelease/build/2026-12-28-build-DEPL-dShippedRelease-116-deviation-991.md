# DEPL-dShippedRelease-116 deviation 991 — the pages that state what the close and the disposal print are changed

**Serves:** deviation DEPL-dShippedRelease-116

- **Departs from:** `DEPL-dShippedRelease-116@rev-6` [5 user docs]
- **Hand-off:** spec-to-code
- **Before:** The checklist reads user docs as N/A, and Files touched lists no page.
- **After:** `help/deploy.md` and the README of each of the two kits state the new line of the close, the new refusals of the disposal and the new flag.
- **Cause:** builder discovery
- **Reason:** A person reads `no workflows kit` in the output of two commands that page explains, so the page would have been wrong.
- **Evidence:** `tools/loop/deploy_items.py#NO_REVIEW_KIT`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-116
- **Made-by:** lease-dShippedRelease
- **Origin:** written
