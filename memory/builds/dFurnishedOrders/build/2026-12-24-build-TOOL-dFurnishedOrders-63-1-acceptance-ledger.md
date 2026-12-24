# TOOL-dFurnishedOrders-63 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-63
**Caused-by:** TOOL-dFurnishedOrders-63

No merge bar, no self-test suite and no gate leg was run by this pass. The observations are probes on node a, 2026-12-24, from base `35696d6024`, each in scratch repositories outside the tree. OWED to the main loop: the gates of the spec's section 6, the whole-suite run of `tools/memory-tree/transition-audit.test.sh`, and the widen record of that suite's `shell-role` row.

**Evidences:** TOOL-dFurnishedOrders-63
- AC1 — `bash probe.sh <repo root> .githooks/commit-msg <scratch dir>` — over the built hook it printed `driver exit 1`, `redfix exit 1`, `terminal exit 1` and `commits 1`, then `rule=git:commit-msg/check-commit` and after it `rule=git:commit-msg/red-fix-trailer`, both with `session=fx-session` and `actor=self`, and no other journal line. Over the hook at `5a2644f0` the exits were the same and the `check-commit` line was absent.
- AC2 — `grep -nE '^(py=""|load_python\(\)|write_refusal_exit\(\))' .githooks/commit-msg` — it printed `py=""`, `load_python()` and `write_refusal_exit()` in that order and nothing else, and `diff` of the sorted lines of `5a2644f0:.githooks/commit-msg` against the sorted built hook printed nothing.
- AC3 — `diff` — over the two `driver.out` files it showed one line, the base hook's `load_python: command not found`; over the two `redfix.out` files and the two `terminal.out` files it printed nothing.

The new arm's body, the F12 block of the suite cut out and run alone in a scratch repository, read RED over the hook at `5a2644f0`, on its journal assertion only, and GREEN over the built hook. The suite around it was not run.
