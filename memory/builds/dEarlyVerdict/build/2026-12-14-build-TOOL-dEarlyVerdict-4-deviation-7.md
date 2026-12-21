# TOOL-dEarlyVerdict-4 deviation 7 — the selection arm declares GOV_KITROOT=tools so its stub under tools/ resolves

**Serves:** deviation TOOL-dEarlyVerdict-4

- **Departs from:** `TOOL-dEarlyVerdict-4@rev-1` [§6 AC4]
- **Hand-off:** spec-to-code
- **Before:** the AC4 scratch repository holds .githooks/pre-commit, a tracked tools/lib/resolve-python.sh and a stub tools/memory-tree/ratchet.py printing its argv
- **After:** the arm scratch repository also holds .githooks/gate-env.sh declaring GOV_KITROOT=tools, as the frozen-spec arm does
- **Cause:** builder discovery
- **Reason:** resolve_kit_gate memory-tree ratchet.py tries the install receipt, memory-tree/ratchet.py at the root and GOV_KITROOT only, so with no declaration a stub under tools/ resolves nowhere and the block prints its announced skip instead of starting the stub
- **Evidence:** .githooks/pre-commit#resolve_kit_gate
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-4
- **Made-by:** lease-dEarlyVerdict
