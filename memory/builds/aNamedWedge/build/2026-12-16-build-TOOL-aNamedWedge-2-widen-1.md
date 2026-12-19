# TOOL-aNamedWedge-2 widen 1 — shell-role widened

**Serves:** widen TOOL-aNamedWedge-2

- **Population:** shell-role
- **Keys:** `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.evidence.test.sh`
- **Reason:** TOOL-aNamedWedge-2 bounded measure_foreign's ps -ef read through a file (run-gates.sh 3939 -> 3941, DERIVED by sh_hygiene.py --shell-role --measure at 8573f699) and added its evidence arm (run-gates.evidence.test.sh 2973 -> 2993, same measure); the owner chose 'Widen both' on 2026-12-16, and each row is set to its measured count
- **Caused-by:** TOOL-aNamedWedge-2
