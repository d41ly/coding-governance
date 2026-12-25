# TOOL-dTwinnedHeads-2 deviation 3 — five files carried the tree-kill block inline before this unit, not four

**Serves:** deviation TOOL-dTwinnedHeads-2

- **Departs from:** `TOOL-dTwinnedHeads-2@rev-1` [8. Open questions]
- **Hand-off:** spec-to-code
- **Before:** F1 prices option (a) as one more graded copy of a block four files carry, and section 4 names only `tools/memory-tree/gotchas.py` as missing from the docstring's list of three.
- **After:** `tools/roles/handoff.py` is the sixth inline carrier. The docstring of `tools/lib/run_tree_kill.py` points at the marker and lists no carrier, as section 4 asks, so it is right for all six.
- **Cause:** builder discovery
- **Reason:** `tools/govkit/steps/unattended_dissolve.py` holds the marker too, and the spec counts it nowhere. The pick of option (a) and the code are unchanged by it.
- **Evidence:** tools/govkit/steps/unattended_dissolve.py#run_tree_kill
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dTwinnedHeads under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dTwinnedHeads-2
- **Made-by:** lease-dTwinnedHeads
- **Origin:** written
