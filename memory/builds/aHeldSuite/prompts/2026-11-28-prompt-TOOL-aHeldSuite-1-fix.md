# Fix — aHeldSuite: TOOL-aHeldSuite-1, the three reds the close's direct runs found

**Serves:** research TOOL-aHeldSuite-1
**Caused-by:** TOOL-aHeldSuite-1

## The prompt

> Allow the one line (Recommended)

## The brief

### Goal
Revise the spec to rev-4 and build three more inline red fixes, each followed by its red-fix record, the reds that
the close's direct runs at 743f3709c found once items 2 and 4 let both suites run further. §7 F1 (a) covers the two
drift-audit ones; the owner allowed the one `drift_report.py` line, answering "Allow the one line (Recommended)" to
"Ten drift-audit gate-health arms are red because the `--gate-health --fixture` mode in
tools/drift-audit/drift_report.py copies only build_records.py, design_lib.py and tree_lib.py into its scratch repo.
build_records.py now also needs id_grammar.py and backlog.py. The fix adds those two names to one tuple (prototyped: all
five fixture cases pass). The spec lists drift_report.py as a non-goal, so your F1 ruling says file it. Allow this
one-line fixture change in drift_report.py, or file it?" §3's Non-goal on `drift_report.py` is narrowed to admit
exactly that tuple and nothing else in the file.

Every fix below was prototyped by the main loop in a scratch copy of the tree under `%TEMP%/hsp`: each red reproduced
first, then green with the fix.

### Items
5. `tools/codebase-map/selftest.py#test_remedy_paths_are_real`: the e2e fixture's `(repo / ".git").mkdir()` becomes a
   real repository with one commit, made after the fixture files are written and before `--scaffold` runs:
   `git init -q`, `git add -A`, `git commit -qm "e2e fixture" --no-verify`, under an env with `GIT_CONFIG_GLOBAL`
   set to `os.devnull`, `GIT_CONFIG_NOSYSTEM=1` and author and committer names and emails set. Red at HEAD:
   `map_lib.MapError: --seed-baseline: no HEAD: fatal: not a git repository ..., so the seeded rows have no sha to
   carry` (`tools/codebase-map/gen_map.py@4f3a12aa:168`). Caused by 3a7a51471 (TOOL-dWitnessedBar-16), which made
   `--seed-baseline` read HEAD's sha; masked until item 2 by the coverage_join red at the same arm. Leg
   `codebase-map kit selftest`, record under `memory/builds/dWitnessedBar/build/`, unit TOOL-dWitnessedBar-16.
6. `tools/drift-audit/selftest.py#test_source_cited_ids`: the arm "citations: the report returns in a tree with
   drift-audit and no id grammar kit" tests `(r / resolve_grammar_name() / "id_grammar.py").exists()`, not the
   directory alone. Red at HEAD: "the fixture unexpectedly has an id grammar kit beside it". `resolve_grammar_name()`
   answers `memory-tree` since 2d03321ab, and since 3a7a51471 `make_repo` lays out `memory-tree/` for the ledger
   factory without `id_grammar.py`, so the directory exists and the kit does not. Caused by 3a7a51471. Leg
   `drift-audit selftest`, record under `memory/builds/dWitnessedBar/build/`, unit TOOL-dWitnessedBar-16.
7. `tools/drift-audit/drift_report.py`, the gate-health `--fixture` mode's copy list
   `("memory-tree", ("build_records.py", "design_lib.py", "tree_lib.py"), …)` gains `backlog.py` and `id_grammar.py`,
   sorted. Red at HEAD: ten gate-health arms, `ModuleNotFoundError: No module named 'id_grammar'`; with only
   `id_grammar.py` added, `No module named 'backlog'`, imported lazily by `tree_lib.read_policy_value` through
   `id_grammar.read_slug_policy`. Caused by 202a354a4 (TOOL-dTotalRecall-5), which made `build_records.py` import
   `id_grammar`. Leg `drift-audit selftest`, record under `memory/builds/dTotalRecall/build/`, unit TOOL-dTotalRecall-5.

### Acceptance
Both suites exit 0 run directly at the branch head. Items 5 to 7's arms FAIL at 743f3709c and pass after their fix.
`build_records.py join red-fix` reads 0 owed.

### Gates
`codebase-map kit selftest` and `drift-audit selftest`, run directly; the full bar `bash tools/run-gates/run-gates.sh`,
when no lander runs.

### Non-goals
No change to `coverage_join.py`, `legacy_ledger.py` or `compare_base.py`, and in `drift_report.py` nothing but item 7's
tuple. Nothing under `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` or `tools/policy/`. No
`GATE_SELFTESTS=1` bar, no other held suite, no landing without the owner's explicit ask.
