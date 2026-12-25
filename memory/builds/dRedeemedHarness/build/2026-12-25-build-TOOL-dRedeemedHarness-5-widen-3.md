# TOOL-dRedeemedHarness-5 widen 3 — shell-role widened

**Serves:** widen TOOL-dRedeemedHarness-5

- **Population:** shell-role
- **Keys:** `tools/unattended/pass-tree.sh`, `tools/unattended/pass-tree.test.sh`
- **Reason:** pass-tree.sh exports the variable that stops python writing bytecode, and its suite gains the arm that reads the tree clean between two merges
- **Caused-by:** TOOL-dRedeemedHarness-5
