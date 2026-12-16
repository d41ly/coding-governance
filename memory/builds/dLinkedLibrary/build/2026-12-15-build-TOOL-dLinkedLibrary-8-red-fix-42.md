# TOOL-dLinkedLibrary-8 red-fix 42 — every held leg is budgeted, every budget row resolves fixed in d6ebb41f

**Serves:** red-fix TOOL-dLinkedLibrary-8

- **Leg:** every held leg is budgeted, every budget row resolves
- **Red line:** row 'loop definition fixtures' carries plants=59, and tools/loop/loop_lib.py's PLANTS holds 61 plant(s) once imported, the count its self-test runs
- **Files:** tools/run-gates/selftest-budgets.txt
- **Commit:** d6ebb41fba6807ade0597262e6eebfbd66f7a34b
- **Rerun:** the leg's own command, `run-selftests.sh --check`, exits 0 with `declaration clean — 141 row(s), every held leg budgeted` (PINNED, at d6ebb41f). The reading is 58.6s for 61 plants by direct CLI on node a (PINNED, this session); the row's earlier readings are node d's, and node a runs about 2.1x slower
- **Caused-by:** TOOL-dLinkedLibrary-8
