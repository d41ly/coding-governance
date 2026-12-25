# TOOL-aCountedHours-38 widen 14 — shell-role widened

**Serves:** widen TOOL-aCountedHours-38

- **Population:** shell-role
- **Keys:** `tools/unattended/check-unattended.sh`, `tools/unattended/check-unattended.test.sh`, `tools/unattended/lib-unattended.sh`, `tools/unattended/pass-tree.sh`, `tools/unattended/pass-tree.test.sh`, `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`
- **Reason:** the closing review's fixes sit in the predicate, the three checks that ask it and the dispatch verb, all of them shell already, and the arms sit in the suites that hold those checks
- **Caused-by:** TOOL-aCountedHours-38
