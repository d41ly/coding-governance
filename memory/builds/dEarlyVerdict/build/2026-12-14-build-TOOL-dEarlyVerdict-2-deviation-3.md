# TOOL-dEarlyVerdict-2 deviation 3 — the AC7 fixture declares GOV_KITROOT=tools so the hook reaches its stand-in under tools/memory-tree

**Serves:** deviation TOOL-dEarlyVerdict-2

- **Departs from:** `TOOL-dEarlyVerdict-2@rev-1` [6. Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** AC7 commits a stand-in deviation_join.py under tools/memory-tree and the tracked resolver from tools/lib, and the hook runs the stand-in
- **After:** the AC7 arm also commits .githooks/gate-env.sh holding GOV_KITROOT=tools, the rung that reaches a kit under tools/; the stand-in and the resolver sit where AC7 names them
- **Cause:** builder discovery
- **Reason:** resolve_kit_gate memory-tree deviation_join.py tries an install-receipt row, memory-tree/deviation_join.py at the root, then GOV_KITROOT; a stand-in under tools/memory-tree with none of them is a kit miss, the AC6 skip line, so the commit would never reach the stand-in
- **Evidence:** .githooks/pre-commit#resolve_kit_gate
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dEarlyVerdict under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dEarlyVerdict-2
- **Made-by:** lease-dEarlyVerdict
