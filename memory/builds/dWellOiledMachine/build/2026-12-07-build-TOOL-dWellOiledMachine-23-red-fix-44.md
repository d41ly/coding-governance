# TOOL-dWellOiledMachine-23 red-fix 44 — every held leg is budgeted, every budget row resolves fixed in 6daffb62

**Serves:** red-fix TOOL-dWellOiledMachine-23

- **Leg:** every held leg is budgeted, every budget row resolves
- **Red line:** run-selftests: these HELD legs carry no budget row, so their cost is unbounded by declaration: runtime hook-cap fixtures
- **Files:** skills/session-kickoff/manifest-check.test.sh, tools/govkit/subject-pins.tsv, tools/run-gates/selftest-budgets.txt
- **Commit:** 6daffb622293c8ea8cee2f34ab2fd8e88d1f2d9a
- **Rerun:** bash tools/run-gates/run-selftests.sh --check: declaration clean — 139 row(s), every held leg budgeted, 0 finding(s)
- **Caused-by:** TOOL-dWellOiledMachine-23
