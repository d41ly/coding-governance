# TOOL-aLoweredFloor-12 widen 2 — shell-role widened

**Serves:** widen TOOL-aLoweredFloor-12

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.test.sh`, `tools/run-gates/run-gates.evidence.test.sh`, `tools/gate-lint/fork-count.sh`
- **Reason:** the owner's answer of 2026-12-03, 'Runner to Python, widen tests', approved widening the test suites' and fork-count.sh's rows; after unit 12 moved the runner's logic to Python and rewrote the suites' var-pipe sites, the counter measures run-gates.test.sh 3370 (3315 at the build base d6688718, so 61 lines are main's), run-gates.evidence.test.sh 2973 (2522 at the base, so 42 are main's) and fork-count.sh 348 (344 at the base), all DERIVED by sh_hygiene.py --shell-role --measure at 19a8ea1c; each row is set to its measured count
- **Caused-by:** TOOL-aLoweredFloor-12
