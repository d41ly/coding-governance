# Fold — aLeashedReaper: the departures of units 1 and 2 folded into their specs

**Serves:** research TOOL-aLeashedReaper-1 TOOL-aLeashedReaper-2
**Caused-by:** TOOL-aLeashedReaper-1

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, as the brief records it. This record folds what the build passes and the review's fold departed from.

## The brief

### Goal
FOLD: fold each deviation record listed under Items into its unit's spec: `memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-1-deviation-1.md`, `memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-1-deviation-2.md`, `memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-1-deviation-4.md`, `memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-1-deviation-5.md`, `memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-1-deviation-6.md`, `memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-1-deviation-7.md`, `memory/builds/aLeashedReaper/build/2026-12-23-build-TOOL-aLeashedReaper-2-deviation-3.md`.

### Items
1. Into `memory/builds/aLeashedReaper/spec/2026-12-23-spec-TOOL-aLeashedReaper-1.md`, records 1, 2, 4, 5, 6 and 7, each at the section its **Departs from** line names and wherever else that spec states the old behaviour: the scope items, the bounds table, the inventory, the acceptance criteria and the risks.
2. Into `memory/builds/aLeashedReaper/spec/2026-12-23-spec-TOOL-aLeashedReaper-2.md`, record 3.
3. Record 7 replaces record 2: `python3` is an interpreter image, and the limit is the one record 7 states.
4. The start limit is 5 minutes by the owner's answer of 2026-12-23. The ruling of 2026-12-22 said two; the spec states both with their dates.
5. Three more behaviours of the fold stand in the built code with no record, since the first text left them open. State each where the spec speaks of it, after reading it in the code: a listed msys parent is a live one whatever its age (`cmd_residue`); a conf with no `PROCMON_OWNER_` key is one line and exit 0 (`OwnerUndeclared`); and the wrapper's interrupt trap takes the same bounded steps, which wait for the children too (`remove_runner_tree`).

### Acceptance
- `python tools/memory-tree/build_records.py fold` over each unit's records exits 3, already folded.
- Each spec gains one revision, rev-2, and its section 9 line names the records it folded.
- No spec states a behaviour that a later record of its unit replaced.

### Gates
None in this pass. The main loop runs the memory checks after it.

### Non-goals
- Change no product code, no design of a unit, and no other spec.
- Commit nothing: the main loop commits.

### Limitations
- Both units are CLOSED and stay CLOSED. The fold records what their passes already built.
- A figure with a unit is pinned on its line: an id, PINNED with its date, or DERIVED.

### Reuse
- The **After** line of each record holds the sentence to state.
