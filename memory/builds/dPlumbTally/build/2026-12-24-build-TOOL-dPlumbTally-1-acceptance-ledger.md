# TOOL-dPlumbTally-1 — acceptance ledger

**Serves:** journal TOOL-dPlumbTally-1
**Caused-by:** TOOL-dPlumbTally-1

This pass ran no merge bar, no gate leg and no self-test suite. `F` is the fixture repository section 6 describes,
built at a short path under `%TEMP%` and run with three copies of the module: the one at `a0e53168`, this unit's, and
this unit's with the narrowed run taken out of `tries`.

**Evidences:** TOOL-dPlumbTally-1
- AC1 — `python tools/run-gates/pass_shell.py --base e0f261ed` — the module at `a0e53168` printed one finding for each
  of `tools/run-gates/run-gates.sh`, `tools/unattended/unattended.sh` and `tools/unattended/check-unattended.sh` and
  exited 1. This unit's printed nothing and exited 0.
- AC2 — `P` over the commit that adds a line and no site to `fx/use.sh` — the module at `a0e53168` printed `the scan no
  longer finds it` and exited 1. This unit's printed no `FINDING shell` line and exited 0.
- AC3 — `P` over the commit that adds the second `$(pure b)` — one finding holding `declares 1 site(s)` and `the scan
  measures 2`, then the `ratchet.py widen` remedy, exit 1. The module at `a0e53168` told the reader to delete the row.
- AC4 — `P` over the commit of `NOTES` alone, then of a `.test.sh` alone — the first printed the NOTE `no shell source
  among the touched paths` and exited 0; the second printed a `printf-subst` finding on the suite and exited 1. With the
  narrowed run taken out, the first lost its NOTE.
- AC5 — `git grep -n -i "spawn"` over `pass_shell.py`, `pass-legs.sh`, the kit's README and `help/pass-legs.md` — each
  says the spawn-idiom row is measured over the bar's own population and its findings are kept for touched files, and
  none says that scan runs over only the touched files.
- AC6 — `git diff 1142b3cb` over the canary suite — five `check_pl_value` calls added, the skip at `n=$((n+27))`, and
  `FLOOR_ASSERTIONS` at 635 under a comment line naming this unit.
- AC7 — `python tools/run-gates/pass_shell.py --base HEAD~1` — it reads the committed range, so it runs after this
  commit and its reading is in the pass's return. The `shell-role` row was set to 3834, the count of the suite's lines
  that are neither blank nor a comment, PINNED 2026-12-24; `tools/run-gates/pass-legs.sh` stays at its row of 323.

OWED to the main loop at the close: the 14h2 sub-case of `tools/run-gates/run-gates.test.sh`, observed red with the
module at `a0e53168` in the fixture kit and with the narrowed run taken out, then green; every leg section 7 names; and
the `run-gates canary` suite, which is held and runs only on the owner's typed `slow suites:` line.
