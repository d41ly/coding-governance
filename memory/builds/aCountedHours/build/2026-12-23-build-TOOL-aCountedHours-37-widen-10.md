# TOOL-aCountedHours-37 widen 10 — shell-role widened

**Serves:** widen TOOL-aCountedHours-37

- **Population:** shell-role
- **Keys:** `tools/run-gates/pass-legs.sh`, `tools/run-gates/run-gates.test.sh`, `tools/workflows/unattended-build.test.sh`
- **Reason:** the --at run cuts, waits on and removes a git worktree and a process group from shell, and its arms sit in the two suites that already hold the pass-leg runner's and the unit harness's
- **Caused-by:** TOOL-aCountedHours-37
