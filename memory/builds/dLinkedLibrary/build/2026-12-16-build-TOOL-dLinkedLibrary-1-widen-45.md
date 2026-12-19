# TOOL-dLinkedLibrary-1 widen 45 — shell-role widened

**Serves:** widen TOOL-dLinkedLibrary-1

- **Population:** shell-role
- **Keys:** `tools/unattended/adopt-unattended.test.sh`, `tools/unattended/gate-guard.test.sh`
- **Reason:** main's TOOL-aMutedBox-2 (31e600757) grew the gate-guard and adopt-unattended suites and landed at 50ff2d12 with no bar (pushed --no-verify on the owner's call); the reconcile at c760427c2 inherits the growth
- **Caused-by:** TOOL-dLinkedLibrary-1
