# DEPL-dShippedRelease-22 deviation 1265 — one clone a day holds a fresh mirror

**Serves:** deviation DEPL-dShippedRelease-22

- **Departs from:** `DEPL-dShippedRelease-22@rev-9` [4 The cadence]
- **Hand-off:** spec-to-code
- **Before:** A daily row keeps the file near the backlog wherever a node has a host.
- **After:** The row is as written, and the page and the row's comment say that one node of those sharing the remote runs a period, so the file is fresh in its clone alone.
- **Cause:** builder discovery
- **Reason:** The period's lease is on the remote and one node takes it, while the file is in a clone. Another node makes its own copy with sync.
- **Evidence:** `tools/runtime/cadence.py#run_cadence_period`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-22
- **Made-by:** lease-dShippedRelease
- **Origin:** written
