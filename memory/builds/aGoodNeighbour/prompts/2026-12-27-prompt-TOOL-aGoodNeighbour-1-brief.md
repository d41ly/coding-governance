# Brief — aGoodNeighbour: a build of the tag index no longer deletes the rows another live worktree uses

**Serves:** research TOOL-aGoodNeighbour-1
**Caused-by:** TOOL-aGoodNeighbour-1

## The prompt

> Fix the tag index so that one worktree's build no longer deletes the rows another live worktree still uses. Carry it as an unattended run: write the build folder and brief, then `/unattended <slug>`, to landing on main.
>
> Where: `tools/playbook/tag_index.py`, functions `derive_extractor_versions`, `read_live_versions`, `remove_dead_versions` and `build_index`.
>
> Cause, verified on 2026-12-27: `derive_extractor_versions(namespaces, registry_dir)` sets `mt` from the RUNNING kit's memory-tree directory (`tree_lib.__file__`) and hashes the import closure under `[src.parent, mt]`. `read_live_versions` calls it for every worktree, so a worktree whose memory-tree modules differ from the running kit's gets a version it never stores. `remove_dead_versions` then deletes its rows as dead. All ten other worktrees on `INDEX_SCHEMA` 4 computed a wrong version for `ecstatic-merkle-4777b5`. Also check `resolve_extractor_module`, which may have the same fault for modules that live in memory-tree.
>
> Likely fix: when hashing another worktree's registry, use that worktree's own memory-tree directory, for both the modules and their import closure. Keep a worktree's own version unchanged, and keep the refusal when a worktree cannot be read. Look for an existing resolver before adding one.
>
> Done means: a test in the existing fixture arms of `tools/playbook/gov_tag.py`, seen red first, in which two worktrees with different memory-tree modules each build their index in turn and the first one's next read parses no blob; a version no live worktree derives is still collected; `python tools/playbook/gov_tag.py check` and `python tools/memory-recall/check-recall.py` pass; the ask `TOOL-aProppedDoor-14` in `memory/builds/aProppedDoor/BACKLOG.md` is closed if that build has landed on main by then.

— the task message of the session that started this one, 2026-12-27

## Placement

request: 342c2769ce36
placed-utc: 2026-12-27T14:10:07Z
disposition: new
build: aGoodNeighbour
playbook: none
reason: No live build holds this: aSharedRows, which made every build collect, is CLOSED, and the fault spans code of several closed builds. The owner orders a build folder of its own, run to landing on main: a feature, no patch.
evidence: memory/builds/aGoodNeighbour/prompts/2026-12-27-prompt-TOOL-aGoodNeighbour-1-brief.md:7-7; memory/builds/aSharedRows/README.md:41-41; tools/playbook/tag_index.py@b32586c1:233-251; tools/loop/scenarios.toml@b1d4f7a4:11-17; TOOL-aProppedDoor-14
observations: 0
placer: agent
scenarios: scenario.feature
facts: entry=feature; design-only=false
check: pass

## The brief

### Goal
A worktree's extractor versions come out the same whichever worktree's kit computes them, so the collection a build runs deletes only rows no live worktree reads.

### Items
1. Derive another worktree's versions from that worktree's own memory-tree directory, modules and import closure both [planned TOOL-aGoodNeighbour-1]
2. Check `resolve_extractor_module` for the same fault, and close it where it holds [planned TOOL-aGoodNeighbour-1]
3. A fixture arm, seen red first, in which two worktrees with different memory-tree modules build in turn and the first one's next read parses no blob [planned TOOL-aGoodNeighbour-1]
4. A version no live worktree derives is still collected [planned TOOL-aGoodNeighbour-1]
5. Close the ask TOOL-aProppedDoor-14 if its build has landed on main by then [planned TOOL-aGoodNeighbour-1]

### Acceptance
- The new arm is red on the code as it stands and green on the fix. Each worktree of the arm runs its OWN copy of the playbook and memory-tree kits, since one kit imported for both would derive one memory-tree directory for both and prove nothing.
- In the same arm a version whose worktree is removed leaves with the next build that adds one.
- A worktree's own versions are equal before and after the fix, read by the shipped registry of this repository.
- `python tools/playbook/gov_tag.py check` and `python tools/memory-recall/check-recall.py` exit 0.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` at the push boundary, the tag legs and `recall floor` among its legs.

### Non-goals
- No change of `INDEX_SCHEMA`, of the version rule itself, or of which rows a build stores.
- No change to when a build collects, and none to `--gc`'s skip and refusals.
- No protection for a worktree from other worktrees that still run the old kit: they are protected once they carry this.

### Limitations
- The closure rule another worktree would apply is its own `import_walk`; this kit applies its own copy of that rule to the other worktree's files. A change of the rule itself is not covered.
- Two live sessions may be landing on main while this runs.

### Reuse
- The seam is `resolve_kit_dir(home, anchor, here)`, inline in `tools/playbook/policy_value.py`: handed the other worktree's kit directory it answers that worktree's memory-tree, receipt first. `load_memory_tree` already calls it for the running kit and turns its miss into a `TagError`, which `read_live_versions` already names as a refusal.
- A second cause sits behind the reported one. `derive_closure_version` hashes the closure in absolute path order. With the module under one worktree and memory-tree under another, that order depends on the two worktrees' names, so equal bytes can give another version too. Deriving both directories from one worktree closes both.
- `resolve_extractor_module` never looks in memory-tree. It does fall back to the RUNNING kit's copy of a module the other registry's directory lacks. That fallback is for a fixture registry with no kit beside it; for a real worktree it answers a version that worktree cannot store.
- Records: TOOL-aSharedRows-1, PLAY-dOrderedCharter-51, PLAY-dOrderedCharter-55 (S15), TOOL-aPrunedIndex-4, TOOL-dTotalRecall-43 (S21). Recall terms: tag index gc live versions worktree extractor closure version memory-tree directory collect dead kit_rel import_walk.

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
