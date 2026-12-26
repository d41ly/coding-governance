# DEPL-dShippedRelease-71 deviation 845 — an exit row carries the writer's fleet tag, and its writer takes the root

**Serves:** deviation DEPL-dShippedRelease-71

- **Departs from:** `DEPL-dShippedRelease-71@rev-3` [2, Scope S1]
- **Hand-off:** spec-to-code
- **Before:** `write_queue_exit(slug, tree, why)` appends a commit with the keys `exit`, `slug`, `tree` and `why`.
- **After:** `write_queue_exit(slug, tree, why, root)` appends those four, and the landed driver call adds `fleet-tag` after them, as it does on an entry. Both writers go through `write_queue_row`.
- **Cause:** builder discovery
- **Reason:** The landed append names the node on every commit of the chain, and each function of the module takes the root it reads.
- **Evidence:** `tools/loop/deploy_items.py#write_queue_row`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-71
- **Made-by:** lease-dShippedRelease
- **Origin:** written
