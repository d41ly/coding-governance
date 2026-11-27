# Revision brief — TOOL-aTetheredBrood-3, against what unit 2 landed

**Serves:** research TOOL-aTetheredBrood-3
**Caused-by:** TOOL-aTetheredBrood-3

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - G3 Clean up: when the owner ends in any way, its whole tree ends within a declared bound without an agent or the owner asking.

## The brief

### Goal
Unit 2 landed as `tools/process-monitor/owner.py`, and its builder's return names where spec 3 says otherwise about it. Make spec 3 true of the landed reader, and take one deduplication into its write set.

### Items
1. Session ids: spec 3 says "The id must be a UUID, as unit 2 reads it". What landed reads `[A-Za-z0-9_-]{8,64}`. Register accepts that shape and still refuses one that could name another folder.
2. The seams as landed: `read_registry` returns a dict of `sessions`, `launchers` and `blind`, and names an absent `sessions/` or `launchers/` folder as blind; `build_owner_edges` returns the edges dict alone; `derive_owner_state` takes a table keyed on winpid; `derive_ownership`'s closing steps as they stand, the stub's final verdict and the second protecting step among them. Every sentence of spec 3 that relies on one of these says what is there.
3. `tools/process-monitor/selftest.py` carries its own copy of the `resolve_bash_py` block, and `owner.py` now carries the same block. The kit carries it once, as `TOOL-dWitnessedBar-57` ruled for the memory-tree kit: the suite imports `scan_bash` from `owner.py` and its copy goes. The naming pin of the lexicon then holds at its declared value.
4. The scratch copies and throwaway kits the suite makes, and any other reader of that block in the suite, still resolve after item 3.

### Acceptance
Spec 3 carries a rev bump and a revision-log line naming this record and passes the spec-format check; an acceptance criterion observes item 3, by the block's count in the kit and by `lexicon.py --check`.

### Gates
The spec-format check over the spec.

### Non-goals
Any other change of design, scope or acceptance; any code; any other unit's spec.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries the word PINNED on its line.

### Reuse
`tools/process-monitor/owner.py` as landed, and `tools/memory-tree/tree_lib.py`, the precedent for one copy per kit.
