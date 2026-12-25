# TOOL-dRedeemedHarness-1 — acceptance ledger

**Serves:** journal TOOL-dRedeemedHarness-1
**Caused-by:** TOOL-dRedeemedHarness-1

This pass ran no merge bar and no self-test suite. Every line below is a probe over a scratch fixture, with the
function or the setup it reads cut by `awk` out of the changed suite. The suites themselves have not run.

**Evidences:** TOOL-dRedeemedHarness-1
- AC1 — `seed_fixture_kits <kit dir> memory-tree` over a repository holding the driver and its library —
  `load_slug_class` returned 2 before the call and 0 after it, and `read_record_keys` returned 0; `git status
  --porcelain -uall` showed no `__pycache__`, which `--ignored` did. In a directory no repository held, both
  returned 0 as well.
- AC2 — `derive_kit_files` over a copy of the memory-tree kit whose `id_grammar.py` loads a throwaway module
  through `load_sibling` — the module was printed. With `tree_lib.py` deleted the read exited 1 with
  `FAIL fixture-kits: memory-tree: the read of ...`. A typed list in place of the read failed both lines.
- AC3 — `mkfixture` of the brief-recorded and pass-order suites, each graded by the leg copied inside it — each
  leg printed `graded 1 closed unit(s)` and exited 0. With `commit_trailers.py` removed each exited 2 on its
  subject cache.
- AC4 — `seed_loop_kit` cut from the gate suite, over a scratch tree — `cmp` found `loop_lib.py`,
  `id_grammar.py` and `commit_trailers.py` identical to their sources, and `grep -c 'cp .*id_grammar.py'` over
  the suite printed 0.
- AC5 — `policy.validate` from the seeded copy over a `disposal = "promote-all"` text returned no problem. The
  spec-token checker's copy beside the seeded memory-tree kit printed its `[bar]` line and no `Traceback`; with
  `id_grammar.py` removed it printed a traceback.
- AC6 — the cross-component suite's setup cut into a scratch directory — `--preflight tRun --keepalive-id k1`
  printed `preflight OK`, and two `--dispatch` calls with different `--writes` each printed `dispatch declared`.
- AC7 — `python tools/unattended/fix_keeps.py --fixture --plant writes-product` — it printed
  `fix-of: PASS writes-product`, and the file's other six plants printed PASS too.
