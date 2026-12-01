# Revision — aDeferredReader: F1 resolved, the fixture copy carries legacy_ledger

**Serves:** research TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Deferred disposition

## The brief

### Goal
Resolve fork F1 of the spec as option C, the owner's choice: `build_carried_repo` also copies `legacy_ledger.py` and `coverage_join.py` into the kit copy, the two files `legacy_ledger` and `gen_build_index` need that `LEGACY_FACTORY` (`tools/policy/check_policy.py@8874852d:3729`) already names. `RUN_READER_MODULES` and the production refusal stay as they are. A fixture case run alone then resolves the memory-tree kit from its kit copy, so AC3 and AC4 run each case alone with no `PYTHONPATH` prefix and read its exit code and its own lines, with no guard-trace caveat.

### Items
1. Mark F1 `RESOLVED` in §8 as option C, naming the owner's answer below.
2. S3 gains the copy bullet; AC3 and AC4 drop the `PYTHONPATH` prefix and the guard-trace caveat, and grade the lone run by its exit code and its case lines; §5 and §7's `New arm:` line follow.
3. §3's out-of-scope item keeps only the `kit-root-threaded` bypass in a full run, which this copy does not close, as the follow-up; the missing-copy fault leaves §3, since this unit fixes it.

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

## Owner confirmation

Asked: TOOL-aDeferredReader-1 has an open fork (F1). Its fixture cases, run alone, refuse on a pre-existing fault: the fixture's kit copy lacks `legacy_ledger.py`, so at 9dcc07a99 a lone `reader-coverage-carried` run already reports 9 WRONG. The full `policy fixtures` run can't be the acceptance observation, because spec tokens' bar join refuses a suite there. How should AC3/AC4 be observed?
Answer: C: fix the copy (Recommended)

Asked: Option C needs more than the two files you approved. The spec writer measured it at 9dcc07a99: with only `legacy_ledger.py` and `coverage_join.py` copied, the case still WRONGs on `id_grammar`. Adding `id_grammar.py` crashes it, because sys.modules serves a deleted sub-case's modules. Copying those three and evicting them from sys.modules before each sub-case runs clean: exit 0, 0 WRONG, about 4 minutes. The eviction is untested in the full fixture run; the bar's `policy fixtures` leg would be the first to show a fault. Accept the widened C (spec rev-4)?
Answer: Accept rev-4 (Recommended)
