# TOOL-dWellOiledMachine-39 red-fix 39 — every held leg is budgeted, every budget row resolves fixed in 955f0b1b

**Serves:** red-fix TOOL-dWellOiledMachine-39

- **Leg:** every held leg is budgeted, every budget row resolves
- **Red line:** run-selftests: these HELD legs carry no budget row, so their cost is unbounded by declaration: runtime bindings fixtures
- **Files:** .lexicon.conf, tools/govkit/subject-pins.tsv, tools/push-main.sh, tools/run-gates/selftest-budgets.txt, tools/runtime/bindings.py
- **Commit:** 955f0b1ba705c0612f100d0dcc214960b4dc56c4
- **Rerun:** bash tools/run-gates/run-selftests.sh --check: exit 0
- **Caused-by:** TOOL-dWellOiledMachine-39
