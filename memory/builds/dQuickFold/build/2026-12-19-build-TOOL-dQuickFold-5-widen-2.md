# TOOL-dQuickFold-5 widen 2 — shell-role widened

**Serves:** widen TOOL-dQuickFold-5

- **Population:** shell-role
- **Keys:** `tools/memory-tree/check-memory-hygiene.test.sh`
- **Reason:** both sides of the reconcile grew the suite: main's row holds 3937 lines and this build's row 3908, and the merged suite carries both sets of arms at 3944 lines; a merge of two widened rows takes the count of the merged file
- **Caused-by:** TOOL-dQuickFold-5
