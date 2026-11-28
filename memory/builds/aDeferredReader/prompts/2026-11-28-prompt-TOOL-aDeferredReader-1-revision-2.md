# Revision — aDeferredReader: AC3 and AC4 run fixture cases alone, which refuse at the base

**Serves:** research TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Deferred disposition

## The brief

### Goal
They run single fixture cases on their own: `python tools/policy/check_policy.py --fixture reader-coverage-deferred` for AC3, and `--fixture reader-coverage-carried` among the cases AC4 lists. Run alone, both should refuse before any reader-coverage logic runs. The fault was already in the tree before this unit: `tools/memory-tree/gen_build_index.py@4925052b:518` imports `legacy_ledger` at load time. `legacy_ledger` is not in `RUN_READER_MODULES` (`tools/policy/check_policy.py`, about line 688), and `build_carried_repo` doesn't copy it into the kit copy. So `load_run_readers` refuses with `requires memory-tree, which does not resolve: No module named 'legacy_ledger'`. I reproduced this on the existing `carried-landed` build with no change of mine involved. In the full fixture run it is hidden: the earlier `reader-coverage` case calls `load_tree_lib()`, which puts the real `tools/memory-tree` on `sys.path`, and `legacy_ledger` imports from there. That also means `kit-root-threaded`'s "resolved from the kit copy only" check is partly bypassed in a full run, since `legacy_ledger` comes from the real kit. Fixing it means either adding `legacy_ledger` and whatever it pulls in to the fixture's copy, or changing `RUN_READER_MODULES`, which also changes a production refusal. Both are outside S1–S5, so the spec needs to choose one: name the fix and its files, or restate AC3 and AC4 as cases observed inside the full `policy fixtures` run.

### Items
1. Restate AC3 and AC4 as cases observed inside the full `policy fixtures` run (`python tools/policy/check_policy.py --fixture` with no case named, the run the `policy fixtures` leg makes), each reading its case's lines from that run's output. The main loop confirmed at `9dcc07a99` that `--fixture reader-coverage-carried` run alone already reports 9 WRONG, every one `No module named 'legacy_ledger'`, so the fault predates this unit.
2. Record the fixture-copy fault, and the `kit-root-threaded` bypass it causes in a full run, as out of scope in §3, naming it a follow-up for its own unit. This unit does not fix it.

### Acceptance
`python tools/policy/check_policy.py` exits 0 on the tree. Its output is byte-equal to the `9dcc07a99` output except that the three finding lines are gone and three disposition lines are added. With TOOL-dTotalRecall-26's status set to INPROGRESS in a scratch copy of the tree, the `help.atlas` finding returns. The new self-test case reds on its non-DEFERRED variant.

### Gates
The `policy check` leg, the policy kit's self-test, and the full bar (`bash tools/run-gates/run-gates.sh`).

### Non-goals
Building `gov_map.py` or `gen_atlas.py`; editing `tools/policy/catalogue.toml`, `presets.toml` or `unsummarised-keys.txt`; changing how landed owners or the landed revision are derived; any other arm; `tools/loop/position.py` and `tools/memory-tree/routed_commits.py`.

### Limitations
The carrying specs are read from the working tree, as the reader scan reads code from disk, so a branch that moves a carrying spec out of DEFERRED without building its reader reds on that branch. A key may be carried by specs of builds other than its owner; only the owner build's specs are read, because the owner is the build the catalogue row names.

### Reuse
`design_lib.CARRY` and `parse_binding_lines` (`tools/memory-tree/design_lib.py@0a82987f:121`, `:386`) parse the node binding, reached through `policy.load_design_lib` (`tools/policy/policy.py@fc5a665b:1260`). `tree_lib.HDR_RE` reads the status token, as `derive_landed_builds` reads it (`tools/policy/check_policy.py@8874852d:793`). The existing `disposed` lines of `check_reader_coverage` (`:976`) are where the new line prints. The recall query returned TOOL-dLandedOwners-1 and -3 (the arm's population and its declared dispositions), TOOL-dTrackedAtlas-1 and -5, TOOL-dDeclaredLoop-34, TOOL-dGroundRules-8 and KICK-dKeptSession-19.

