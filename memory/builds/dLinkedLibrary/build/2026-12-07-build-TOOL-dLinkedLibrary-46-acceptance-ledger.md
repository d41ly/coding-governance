# TOOL-dLinkedLibrary-46 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-46
**Caused-by:** TOOL-dLinkedLibrary-46

No merge bar, no self-test suite, no gate leg and no `--selftest` run happened in this pass. Its probes ran
on 2026-12-07 from base `46faa8389`, at the worktree root or over stub modules in the run's scratch
directory. The product is `tools/playbook/code_record.py#run_selftest`, which now runs
`tools/playbook/code_record.py#run_record_arms` (the record's former arms, unchanged) and then
`tools/playbook/code_record.py#run_module_selftests` over `tools/playbook/code_record.py#SELFTEST_MODULES`.
Every line marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-46
- AC1 — `code selftest` — a `python -c` probe called `run_module_selftests` over a scratch directory holding a
  `gov_code.py` stub and a `code_enrich.py` stub, both exiting 0. It printed the `code selftest` line for
  `code_record.py`, then `gov_code.py`, then `code_enrich.py`, each `exit 0`, and returned 0. A second probe
  showed `SELFTEST_MODULES` resolving beside the imported module, where both real files exist. OWED: the real
  `python tools/playbook/code_record.py --selftest` run at the tip, under the `playbook render selftest` leg,
  and both modules' own `--selftest` exits at the pass base, which the brief asked for and the role hook refuses
  inside a pass.
- AC2 — `code selftest — gov_code.py · exit 1` — over the same stubs with a `gov_code.py` that exits 1, the probe
  printed that line and returned 1. With `code_enrich.py` removed, it printed
  `code selftest — code_enrich.py · absent` and returned 2. With the record's own arms passed as failed and both
  modules green, it returned 1. OWED: the scratch copy of `tools/` with the real `--selftest` run, and the RED
  observation of the `New arm:` line (a `gov_code.py` exiting 1, then an absent `code_enrich.py`), at the close.
- AC3 — `{prefix}/playbook/` — a probe of `tools/gate-legs.json` printed the `playbook render selftest` row's argv
  as `bash`, `{prefix}/playbook/adopt-playbook.sh`, `--selftest`, with `{prefix}/playbook/` in its guard.
  `tail -n 2 tools/playbook/adopt-playbook.sh` printed the `code_record.py --selftest` call, then `fi`. Neither
  file moved in this pass. OWED: the `playbook render selftest` leg at the close.
- AC4 — `tools/run-gates/selftest-budgets.txt` — not read: the module seconds come from AC1's real run, which
  this pass cannot make. The row stands at 60 s (PINNED at `b1301b392`). Its reason states 10 s times 1.5
  plus 6.3 s, which is 21.3 s (DERIVED from that reason). The row therefore holds while the two modules' seconds,
  summed and times 1.5 (PINNED in AC4), stay at or under 38.7 s (DERIVED). The row is unmoved. OWED: the close
  reads the `gov_code.py` and `code_enrich.py` seconds from AC1's lines and moves the row if they pass it.
- AC5 — `git grep -n "code record selftest" -- tools/` — printed nothing (exit 1) at the base and again at the pass
  tip. The `code-purpose-pending` `[[ledger]]` table in `tools/playbook/kit.toml` already names
  `leg = "playbook render selftest"`, so S3 had nothing to re-point and `tools/playbook/kit.toml` is unwritten.
