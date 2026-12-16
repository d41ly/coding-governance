# TOOL-dLinkedLibrary-1 widen 41 — annotation-resolve-legacy widened

**Serves:** widen TOOL-dLinkedLibrary-1

- **Population:** annotation-resolve-legacy
- **Keys:** `tools/unattended/unattended.test.sh	TOOL-tFix-1`
- **Reason:** main's TOOL-dFoldedAudit-13 (b42f0dfc9) added a fixture README naming TOOL-tFix-1 inside a printf in the unattended suite, and landed it with no row; the merge of origin/main at cbfe5ed8 brings it here, a fixture id the resolve check cannot resolve by design
- **Caused-by:** TOOL-dLinkedLibrary-1
