# DEPL-dShippedRelease-142 deviation 1074 — the honest return of another node passes or reads unpinned, and is not called stale

**Serves:** deviation DEPL-dShippedRelease-142

- **Departs from:** `DEPL-dShippedRelease-142@rev-3` [2 S1]
- **Hand-off:** spec-to-code
- **Before:** S1 admits a `key` that starts at the one base `read_pin_range` answers on this node, and at no other.
- **After:** The `key` is held to the landing by the rule a report's range is held to. On the node that landed, the tip the graph answers passes beside the recorded one. On a node that derives its tip, a return which starts later is refused as `unpinned`.
- **Cause:** builder discovery
- **Reason:** Two nodes can pin two tips for one landing, so a compare with one base refuses the honest return of the other node as another landing's. DEPL-dShippedRelease-90 settled that for a report, and its rule now serves both.
- **Evidence:** `tools/loop/deploy_items.py#test_range_names_landing`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dShippedRelease under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** DEPL-dShippedRelease-142
- **Made-by:** lease-dShippedRelease
- **Origin:** written
