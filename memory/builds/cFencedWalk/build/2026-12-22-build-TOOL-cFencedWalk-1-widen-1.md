# TOOL-cFencedWalk-1 widen 1 — shell-role widened

**Serves:** widen TOOL-cFencedWalk-1

- **Population:** shell-role
- **Keys:** `.githooks/pre-push`, `.githooks/pre-push.test.sh`, `tools/memory-tree/adopt-memory-tree.sh`, `tools/memory-tree/check-memory-hygiene.test.sh`, `tools/run-gates/post-merge.sh`, `tools/run-gates/run-gates.evidence.test.sh`, `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.test.sh`, `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`
- **Reason:** the port of cFencedWalk adds its verdict to the bar's attribution, one parse-only conf reader to the hook and post-merge, a listing to the scaffold, and the arms that hold them; each extends a mechanism that is shell on main, so moving it to Python is a rewrite of the runner and the hook that no unit of this build scopes
- **Caused-by:** TOOL-cFencedWalk-1
