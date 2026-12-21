# TOOL-dWellOiledMachine-1 widen 110 — shell-role widened

**Serves:** widen TOOL-dWellOiledMachine-1

- **Population:** shell-role
- **Keys:** `tools/hooks/actions-free.fixture.sh`, `tools/hooks/scratch-guard.test.sh`, `tools/roles/adopt-roles.test.sh`, `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.test.sh`, `tools/runtime/gate-guard.test.sh`, `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`
- **Reason:** the reconcile with origin/main 7ed4584d joins dSettledFork's growth of these four files to this build's; each row takes the merged tree's measured count (259, 2541, 826, 18441), which is neither side's ceiling, and `tools/unattended/gate-guard.test.sh`'s row, widened by dSettledFork-5, lives on at `tools/runtime/gate-guard.test.sh`, where TOOL-dWellOiledMachine-28 moved the file. The reconcile with d840c6fe kept this branch's rows for `adopt-roles.test.sh`, `run-gates.sh` and `run-gates.test.sh` over main's widened ones (dGradedGrowth-11 widen 3, dLeanLanding-3 widen 4), and `unattended.sh`'s row over this branch's own growth; each now takes the merged tree's count (2843, 4085, 3766, 13105)
- **Caused-by:** TOOL-dWellOiledMachine-1
