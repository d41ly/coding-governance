# TOOL-aHeldSuite-1 — acceptance ledger

**Serves:** journal TOOL-aHeldSuite-1
**Caused-by:** TOOL-aHeldSuite-1

Every reading is node a's, 2026-11-28. The codebase-map suite read 63 executed, 0 failed again at 4e256265b, after the encoding fix (PINNED, 2026-11-28). The arm criteria AC1 to AC4, AC7 and AC8 were observed inside each suite's whole
direct run, `python tools/codebase-map/selftest.py` and `python tools/drift-audit/selftest.py`, at f3f4bbe12, which
executes every named arm; the per-arm probe scripts the spec sketches were not run separately. Those runs read 63
executed, 0 failed and 538 executed, all passed (PINNED, 2026-11-28). The reds were observed by the same two suites run
whole at 9dcc07a99, at each causing commit and its parent in detached worktrees under `%TEMP%/hs`, and at 743f3709c.

**Evidences:** TOOL-aHeldSuite-1
- AC1 — `test_kit_commits_to_abspath` — "kit commits to abspath, never resolve() (review B2)" reads ok at f3f4bbe12; it FAILed at 9dcc07a99 naming `_KIT_DIR = str(Path(__file__).resolve().parent)`.
- AC2 — `test_gate_template_finds_the_kit` — "gate template finds the kit at any prefix" and "printed remedies name real paths; the remedy runs" (`test_remedy_paths_are_real`) read ok at f3f4bbe12; at 9dcc07a99 the first FAILed on `No module named 'coverage_join'` and the second on `codebase-map requires the memory-tree kit's coverage_join.py`.
- AC3 — `test_baseline_additions_from_git` — "baseline additions: graded against the base, absent base is no comparison" reads ok at f3f4bbe12; it FAILed at 9dcc07a99 with `({}, 'compared at upstream/main tip')`.
- AC4 — `test_backlog_ask_signals` — the four waiver arms ("a waived spec is silent", "TRACE_WAIVER reads the registry where it is declared", "a waiver row whose spec is gone becomes a finding of its own", "the verb beside a waiver row reports the row stale, naming the declaration") and the shards-mode arms read ok at f3f4bbe12 with no traceback; at 9dcc07a99 the four FAILed as "not a ledger row, so it waives nothing" and the suite ended in `FileExistsError` naming `asksignals\memory-tree`.
- AC5 — `$TEMP/hsc` — run in detached worktrees under `%TEMP%/hs` rather than a clone, each suite whole: AC1's arm FAILs at 3b9d71f75 and is absent at its parent; AC2's two arms FAIL at 9cb93347d and pass at 9cb93347d^ (exit 0); AC3's arm FAILs at 3a7a51471 and is absent at its parent; AC4's four waiver arms FAIL at 3a7a51471 with the `FileExistsError`, and pass at 3a7a51471^, where the suite passes `test_backlog_ask_signals`.
- AC6 — `build_records.py join red-fix` — exit 0, `0 owed`, at 8040bed83 and again at 4e256265b; the fix commits are the seven of §4 and e07c2f863, the encoding-posture pass leg's inline fix, recorded as red-fix 1 of this build.
- AC7 — `test_remedy_paths_are_real` — "printed remedies name real paths; the remedy runs" reads ok at f3f4bbe12; at 743f3709c it FAILed with `--seed-baseline: no HEAD`.
- AC8 — `test_source_cited_ids` — "citations: the report returns in a tree with drift-audit and no id grammar kit" reads ok at f3f4bbe12; at 743f3709c it FAILed with "the fixture unexpectedly has an id grammar kit beside it".
- AC9 — `--gate-health --fixture` — the five cases `differs`, `lower`, `short`, `write` and `held` each read "gate-health fixture <case> ok" in the drift suite's run at f3f4bbe12; at 743f3709c each FAILed on `No module named 'id_grammar'`.
- AC10 — `$TEMP/hsc` — observed at 743f3709c in the worktree itself, by the two suites run whole, not in a clone: AC7's, AC8's and AC9's arms FAIL there, as AC7 to AC9 above record.
- AC11 — `git log --format=%h -S` — the builder of items 5 to 7 ran the three commands and read 3a7a51471, 3a7a51471 and 202a354a4.
- seen-red — `codebase-map kit selftest` — red `9dcc07a99` — green `f3f4bbe12` — the pre-fix lines as they stood at origin/main, run whole: the `resolve()` line, the two fixtures without memory-tree, the sha-in-note assertion; the bare `.git` mkdir read red at 743f3709c, behind them
- seen-red — `drift-audit selftest` — red `9dcc07a99` — green `f3f4bbe12` — the pre-fix lines as they stood at origin/main, run whole: the three-field waiver rows and the bare mkdir; the directory predicate and the three-file tuple read red at 743f3709c, behind them
