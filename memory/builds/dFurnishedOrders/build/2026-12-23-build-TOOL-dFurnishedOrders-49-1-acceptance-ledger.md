# TOOL-dFurnishedOrders-49 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-49
**Caused-by:** TOOL-dFurnishedOrders-49

No merge bar, no self-test suite and no gate leg was run by this pass. The observations are probes over this work tree, the retained `gate-run` windows and a scratch fixture under `%TEMP%`, removed after, on node d, 2026-12-23, from base `84747fe3d5`. OWED at the close: the gates of the spec's section 7, and the RED-first observation, inside its suite, of the case `interrupt` of arm 75 of `adopt-roles.test.sh` with a stub that exits before writing its pid.

**Evidences:** TOOL-dFurnishedOrders-49
- AC1 — `git log` — read with the `Pass:` trailer of each commit, it gave a non-empty set of paths outside `memory/` for `TOOL-dFurnishedOrders-45` and for `TOOL-dFurnishedOrders-46`; the two share no path, and the second holds paths under `tools/lib/`. S1 is observed by it, and it was held.
- AC2 — `grep -n -E "dispatch · item [0-9a-f]+ TOOL-dFurnishedOrders-46 · reason "` — the row it printed names `tools/lib/resolve-python.test.sh`. S2 is observed by it, and it was held.
- AC3 — `git show 59a8b7ad9f:tools/run-gates/selftest-budgets.txt` — the tree's budget of the `roles adopter self-test` row is that commit's plus `ceil(1.5 * S)`, `S` read from the note of `TOOL-dFurnishedOrders-46`; `git grep -n -F "ceil(1.5 * S)"` over unit 46's spec printed its AC4 line. S3 is observed by it, and it was held.
- AC4 — `git rev-parse --git-common-dir` — the note's command, cut from the row and run from this worktree's root, from `tools/roles` and from the main checkout, printed no row each time, and with `govkit selfcheck` for the leg's name it printed rows from each. The row holds its budget at `a8c03114cd` and four tab-separated fields, and its note names the command, the date and `max(60, ceil(1.5 * R))`. S4 and S5 are observed by it.
- AC5 — `subprocess.Popen.wait` — the body of the case, cut from the suite and run over the canonical `run_bounded`, passed with the suite's stub: the interrupt reached the caller, the pid file named the live child, and the child ended. With a stub that exits before writing, it waited out the landed bound, failed, and printed `DEAD PROBE: stub never started`. S6 is observed by it.
