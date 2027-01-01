# TOOL-aProppedDoor-5 widen 5 — shell-role widened

**Serves:** widen TOOL-aProppedDoor-5

- **Population:** shell-role
- **Keys:** `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`, `.githooks/commit-msg`, `.githooks/pre-push`, `.githooks/pre-push.test.sh`
- **Reason:** the one rule that refuses a build's work while it has no live run, the narrowing and the push block of the two hooks that ask it, and the arms of the two suites that grade it
- **Caused-by:** TOOL-aProppedDoor-5
