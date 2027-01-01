# Compare: units 35, 39, 44 and 50 against the tree at 13ad8a5c

**Serves:** research TOOL-dIndexedDesign-35
**Caused-by:** TOOL-dIndexedDesign-35

## The brief

### Goal

Say, for each of `TOOL-dIndexedDesign-35`, `TOOL-dIndexedDesign-39`, `TOOL-dIndexedDesign-44` and `TOOL-dIndexedDesign-50`, whether anything is left to build at `13ad8a5c35c36780cc867fca52c2a55fa329303b`. Unit 16's pass commit is that sha, and it landed scope items of all four.

### Items

1. Read each unit's spec under `memory/builds/dIndexedDesign/spec/`, its Scope and its Acceptance criteria.
2. Make each criterion's observation at that sha, with the command the criterion spells, or probe the landed function that took its place, and test its `Red when:` by the staged copy it names, in a scratch directory. The run's pinned base is `bafb40d45d5be4dfc1e8d1bc1501e3119e468a4f`.
3. Say whether unit 44's `New arm:` stands in `tools/workflows/tier2-review.test.sh` at that sha, naming the arm's lines by their text. Run no `*.test.sh` suite.
4. Where a criterion needs a gate leg's command, or a ledger that does not exist yet, name it as the main loop's to observe.
5. Sort each unit: `nothing left`, `small edit` with the false words, or `real build` with the absent behaviour.

### Acceptance

One row per criterion: the command run, what it printed, and holds, false or owed.

### Gates

None.

### Non-goals

No file under the repository is written, and no spec, code or record is changed.

### Limitations

Scratch files go under `D:/tmp/claude/s/412824295917/scratchpad`, spelled absolute. State no figure you did not read from a command's output.
