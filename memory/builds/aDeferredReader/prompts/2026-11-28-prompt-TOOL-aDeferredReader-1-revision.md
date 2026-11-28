# Revision — aDeferredReader: S5 names the README row by a table and cells the pin does not hold

**Serves:** research TOOL-aDeferredReader-1
**Caused-by:** TOOL-aDeferredReader-1

## The prompt

> Clear the `policy check` red on `origin/main` (`9dcc07a99` when this was written). Its arm `arm_reader_coverage` in `tools/policy/check_policy.py` finds no reader for three catalogue keys owned by dTotalRecall: `help.atlas`, `memory.map-budget` and `memory.map-overflow`.

> Deferred disposition

## The brief

### Goal
S5's first bullet in `memory/builds/aDeferredReader/spec/2026-11-28-spec-TOOL-aDeferredReader-1.md` names a row that doesn't exist where it says: "The `arm_reader_coverage` row of its `Each arm in an adopter` table (`tools/policy/README.md@c8887f40:558`) names the carriers read in its reads cell and the disposition in its reds cell." Line 558 is in a different table. The pin's blob hash matches HEAD, but line 558 sits in the `## The arms` table (starts at line 545). Its columns are `| Arm | Reads | Finds |`, so it has a reads cell, but the cell the spec calls "reds" is headed `Finds`. The named table has different columns. `## Each arm in an adopter` starts at line 919. Its columns are `| Arm | In an adopter it grades | When its subject is absent |`, and its `arm_reader_coverage` row is line 964. That row has neither a reads cell nor a reds cell. The line pin and the cell names point at the line-558 row; the section name points at the line-964 row. Picking one myself would mean building the intersection, so the spec needs a revision. Most likely fix: rename the table to `The arms` and the "reds cell" to the `Finds` cell. If the line-964 row should change too, the spec needs to say what goes in its cells.

### Items
1. Revise S5's first bullet so the table, the line pin and the cell names agree: the `arm_reader_coverage` row of `## The arms` at `tools/policy/README.md:558`, its `Reads` and `Finds` cells; say whether the `## Each arm in an adopter` row at line 964 changes, and if it does, what goes in its cells.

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

