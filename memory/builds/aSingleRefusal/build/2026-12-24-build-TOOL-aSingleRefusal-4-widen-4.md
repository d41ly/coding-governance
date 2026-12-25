# TOOL-aSingleRefusal-4 widen 4 — shell-role widened

**Serves:** widen TOOL-aSingleRefusal-4

- **Population:** shell-role
- **Keys:** `.githooks/pre-commit`, `.githooks/pre-commit.test.sh`, `.githooks/pre-push`, `.githooks/pre-push.test.sh`
- **Reason:** the two hooks read a crash apart from a finding and end an entry at a passing test's line, and their suites gain an arm for each rule of the build that had no failing case
- **Caused-by:** TOOL-aSingleRefusal-4
