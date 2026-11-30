# Revision — aDeferredReader: the spec's seven figures pinned

**Serves:** research TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Deferred disposition

## The brief

### Goal
The bar's `writing practice (records and units)` leg reds the spec at 438bc974b on seven unpinned figures:

- pinned-facts: red · memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md · unpinned fact `120 s`: pin it on its line (an id, a path:line, PINNED or DERIVED)
- pinned-facts: red · memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md · unpinned fact `126 s`: pin it on its line (an id, a path:line, PINNED or DERIVED)
- pinned-facts: red · memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md · unpinned fact `215 s`: pin it on its line (an id, a path:line, PINNED or DERIVED)
- pinned-facts: red · memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md · unpinned fact `2420 s`: pin it on its line (an id, a path:line, PINNED or DERIVED)
- pinned-facts: red · memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md · unpinned fact `3 records`: pin it on its line (an id, a path:line, PINNED or DERIVED)
- pinned-facts: red · memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md · unpinned fact `64 s`: pin it on its line (an id, a path:line, PINNED or DERIVED)
- pinned-facts: red · memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md · unpinned fact `79 s`: pin it on its line (an id, a path:line, PINNED or DERIVED)

### Items
1. Pin each of the seven figures on its own line, with the source that owns it: a leg ceiling as `tools/gate-legs.json`'s value or DERIVED from it, a measurement as `(PINNED, 2026-11-28)` beside the run that took it, and a count as DERIVED or PINNED; change no other text of substance; bump the rev and add the §9 line naming this record.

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

