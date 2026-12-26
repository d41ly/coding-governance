# DEPL-dShippedRelease-49 deviation 818 — the landed row is keyed in derive_parent_state, which read_parent_state calls

**Serves:** deviation DEPL-dShippedRelease-49

- **Departs from:** `DEPL-dShippedRelease-49@rev-3` [2, S2]
- **Hand-off:** spec-to-code
- **Before:** `read_parent_state` holds the first-match table, and its `landed` row reads S1 alone.
- **After:** the row is in `derive_parent_state`, the table `read_parent_state` and `resolve_parent_chain` both call at one tip; `read_parent_state` is unchanged.
- **Cause:** builder discovery
- **Reason:** DEPL-dShippedRelease-11 landed the table as its own function, so keying it there moves the answer of the queue read and of the verb together, which the goal needs.
- **Evidence:** `tools/loop/deploy_items.py#derive_parent_state`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-49
- **Made-by:** lease-dShippedRelease
- **Origin:** written
