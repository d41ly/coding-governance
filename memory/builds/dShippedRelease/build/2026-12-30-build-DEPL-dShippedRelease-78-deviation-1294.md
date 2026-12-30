# DEPL-dShippedRelease-78 deviation 1294 — a record of a landing is kept whole and gains the class a later run found

**Serves:** deviation DEPL-dShippedRelease-78

- **Departs from:** `DEPL-dShippedRelease-78@rev-15` [2 S52, 6 AC42]
- **Hand-off:** spec-to-code
- **Before:** A write never replaces `landed-gated` or `landed-ungated` for one commit.
- **After:** It does not, and the later run's class is added as one line `again`, which `land` routes that run by. The plant is `class-held-already` of `deploy_items.py`.
- **Cause:** builder discovery
- **Reason:** With the class kept alone, a second `land` would answer that it landed the commit, where DEPL-dShippedRelease-12 answers `already-held`.
- **Evidence:** `tools/push-main.sh#write_landing_outcome`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-78
- **Made-by:** lease-dShippedRelease
- **Origin:** written
