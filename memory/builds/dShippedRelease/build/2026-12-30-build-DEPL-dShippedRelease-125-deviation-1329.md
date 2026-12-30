# DEPL-dShippedRelease-125 deviation 1329 — the answer of the parents in the queue

**Serves:** deviation DEPL-dShippedRelease-125

- **Departs from:** `DEPL-dShippedRelease-125@rev-11` [2 S33, 6 AC23]
- **Hand-off:** spec-to-code
- **Before:** An unanswerable read exits 2, and an entry is appended where the same slug and tree carries another answer.
- **After:** A refused read exits 2 at `admit`. A tip the remote did not give is `RemoteUnanswered`, exit 4 there, which the lander says to ask again. An entry appended for a changed answer keeps the place of the build's first one, and the line says so. The case is the plant `queue-same-tree-admit`, whose turned answer is planted; the rule that a green verdict turns it is `parents-one-rule`.
- **Cause:** builder discovery
- **Reason:** The lander already tells an outage from a refusal by that exit.
- **Evidence:** `tools/loop/deploy_items.py#write_queue_entry`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-125
- **Made-by:** lease-dShippedRelease
- **Origin:** written
