# DEPL-dShippedRelease-142 deviation 1076 — the record of a clean review states the range its key names

**Serves:** deviation DEPL-dShippedRelease-142

- **Departs from:** `DEPL-dShippedRelease-142@rev-3` [1 Goal, 4 Design]
- **Hand-off:** spec-to-code
- **Before:** The range line of the record is the verb's own, written from the pin.
- **After:** The range line is written from the `key` of the return, once that is found to be this landing's.
- **Cause:** builder discovery
- **Reason:** The review ran over that range, and another node may have pinned it. With it the close's term `landing` reads what the review ran over, and the same return gives the same record on each node.
- **Evidence:** `tools/loop/deploy_items.py#write_clean_record`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-142
- **Made-by:** lease-dShippedRelease
- **Origin:** written
