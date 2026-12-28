# DEPL-dShippedRelease-30 deviation 1085 — every reader of a budget's state counts the draws on its lease, off this node's copy

**Serves:** deviation DEPL-dShippedRelease-30

- **Departs from:** `DEPL-dShippedRelease-30@rev-5` [2 S1 and S3, 4 Inventory]
- **Hand-off:** spec-to-code
- **Before:** S3 has `state` print the root's rows and the lease's draws together, and S1 names `resolve_budget_root` for every draw of this unit.
- **After:** `state`, `ending`, `target` and `count` all read `read_root_budget`, over this node's copy of the lease with no fetch, and the draw alone over the hold it has just written. `derive_patch_origin` answers `resolve_budget_root`'s walk, so a claim's origin decides and not the scenario.
- **Cause:** builder discovery
- **Reason:** One count read two ways would differ between `state` and `ending` of one build. A fetch in `state` would make a session's card wait on a remote.
- **Evidence:** `tools/loop/budget.py#read_drawn_budget`
- **Risk:** additive
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-30
- **Made-by:** lease-dShippedRelease
- **Origin:** written
