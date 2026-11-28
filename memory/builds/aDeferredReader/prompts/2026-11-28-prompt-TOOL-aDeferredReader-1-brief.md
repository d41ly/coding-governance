# Brief — aDeferredReader: reader coverage disposes a key whose reader is deferred

**Serves:** research TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Deferred disposition

## The brief

### Goal
`arm_reader_coverage` stops reding a landed owner's key whose reader is specced but deferred. A graded key with no reader, carried by at least one spec of its owner build (`**Carries:** node:policy-key.<key>`) and by no carrying spec whose status is other than DEFERRED, prints one disposition line naming those specs, after the summary line, instead of a finding.

### Items
1. In `check_reader_coverage` (`tools/policy/check_policy.py`), a graded key with no reader and no `unscanned-readers.txt` row is disposed when its owner build's specs carry it and every such spec is DEFERRED. It is still a finding when no spec carries it, or when any carrying spec has another status.
2. A self-test case in the same file's reader-coverage cases: a fixture whose carrying spec is DEFERRED is green and prints the disposition line, and the same fixture with that spec INPROGRESS is red.
3. The reader-coverage section of `help/policy.md` names the new disposition, its printed line and what brings the finding back.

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

## Drawn from the session

> Their readers, gov_map.py and gen_atlas.py, are specced in dTotalRecall units 14, 15 and 26, and all three are DEFERRED.
— agent, the root-cause turn

> When the bar ran for `a9dcf9393` before its push, `origin/main` was `3d6c1702a`. There dTotalRecall had not landed, so none of its keys were graded.
— agent, the root-cause turn

## Owner confirmation

Asked: The scope: the arm prints a disposition line instead of a finding for a key whose carrying specs are all DEFERRED. That adds three printed lines, so the output is not byte-equal to before minus the three findings. The carriers would be read from the working tree. Go on this scope?
Answer: Go
