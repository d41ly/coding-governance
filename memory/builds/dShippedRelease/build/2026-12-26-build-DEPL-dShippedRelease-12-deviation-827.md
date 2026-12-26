# DEPL-dShippedRelease-12 deviation 827 — the queue reads its builds and their parents at one advertised tip

**Serves:** deviation DEPL-dShippedRelease-12

- **Departs from:** `DEPL-dShippedRelease-12@rev-6` [2, S2]
- **Hand-off:** spec-to-code
- **Before:** An entry is skipped by what `read_parent_state` reads for its slug and for each parent.
- **After:** The queue reads the advertised tip once and asks `derive_parent_state`, the table `read_parent_state` calls, for each; a build is judged once, by its newest entry, its lease first and its parents off its README at the commit it queued.
- **Cause:** builder discovery
- **Reason:** `read_parent_state` fetches every head of the remote on each call, against section 5's one bounded read per admission, and another node's build has no README in this tree.
- **Evidence:** `tools/loop/deploy_items.py#derive_queue_skip`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-12
- **Made-by:** lease-dShippedRelease
- **Origin:** written
