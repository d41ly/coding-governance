# TOOL-aCountedHours-38 widen 11 — shell-role widened

**Serves:** widen TOOL-aCountedHours-38

- **Population:** shell-role
- **Keys:** `tools/unattended/check-unattended.sh`, `tools/unattended/check-unattended.test.sh`, `tools/unattended/lib-unattended.sh`, `tools/unattended/pass-tree.sh`, `tools/unattended/pass-tree.test.sh`, `tools/unattended/unattended.test.sh`, `tools/workflows/unattended-build.test.sh`
- **Reason:** one predicate in the kit's library answers the commit, the merge and the close, its two new callers are shell, and its arms sit in the suites that already hold those callers and the unit harness
- **Caused-by:** TOOL-aCountedHours-38
