# TOOL-aSingleRefusal-5 widen 5 — shell-role widened

**Serves:** widen TOOL-aSingleRefusal-5

- **Population:** shell-role
- **Keys:** `.githooks/pre-commit`, `.githooks/pre-commit.test.sh`, `.githooks/pre-push`, `.githooks/pre-push.runlog.test.sh`, `.githooks/pre-push.test.sh`
- **Reason:** the two hooks refuse a render into a foreign index and a push whose limits check crashed, and their suites gain an arm for each refusal
- **Caused-by:** TOOL-aSingleRefusal-5
