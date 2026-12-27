# Fold: the closing review's fix pass into the specs of units 16 and 46, and the wording ten more owe

**Serves:** research TOOL-dIndexedDesign-46
**Caused-by:** TOOL-dIndexedDesign-46

## The prompt

> Once the reground is complete, run both dIndexedDesign and dShippedRelease builds unattended in their own handoff session.

The owner's request, 2026-12-26. The folds are owed by the build method after each unit's pass.

## The brief

### Goal

FOLD: bring the specs these records name under `memory/builds/dIndexedDesign/spec/` level with what was built, each record naming its own unit, then correct the sentences of item 2:

- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-16-deviation-670.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-650.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-651.md`
- `memory/builds/dIndexedDesign/build/2026-12-27-build-TOOL-dIndexedDesign-46-deviation-652.md`

### Items

1. Read each record's `Before`, `After` and `Risk`, and rewrite the spec section it names to its `After`. Check each against the unit's own pass commits; `git log --grep "Pass: TOOL-dIndexedDesign-<n>"` names them and `git show <commit>:<path>` reads their files. Where the code and a record disagree, leave the section and return the record under `refused` with the line that shows it.
2. Correct the sentences below, which no record names. Each is a claim to check against the tree first; where the tree agrees with the spec, leave it and say so in your return.
   - Unit 45 S1: the literal it lands opens with a pronoun that has no referent; the landed guide's own wording is the text to state.
   - Unit 39 S2 and its Rollout, and unit 53's `consumes-from` rows: any that name a pass commit of a unit that has none. State where the work landed instead.
   - Unit 34's Rollout: the order and the siblings it names against how the build ran.
   - Unit 14 AC6's `cost:` line: the agent count is wrong. Point at ask `TOOL-dIndexedDesign-63`, which holds the size, and state no figure.
   - Unit 10 §7: the `New arm:` lines of `check-playbook.test.sh` and `unattended.test.sh` say no floor moves, and its pass moved them.
   - Unit 11's Inventory lacks `read_set_checks`, minted in `check-playbook.sh`.
   - Unit 3 §7: the `unattended.test.sh` line covers the `--plan` half of AC9 too.
   - Unit 38 lists `tools/workflows/tier2-review.test.sh` under S14, which unit 16's pass had already done.
   - Unit 53 names no arm for its exit-2 path; name the one the suite holds, or return that none does.
   - Unit 8 S5(f): the limit the closing review's M13 asks for, in the words of the landed docstring of `check_feature_designs`.
   - Unit 15: `plan_streams.py check` reads every planned unit, a terminal one as done, and `context` prints one count per other build.
3. One rev bump and one revision-log line per spec you change, naming the records folded or this brief. The status word, and every criterion's label and number, stay as they are.
4. Leave every `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**` and `**Deferred:**` line, and every clause token a carried clause quotes, byte-identical. Edit nothing between the `gen:spec-records` markers. Where a correction would change a clause another unit carries, return it under `refused`.
5. Edit no spec but those of the units the records and item 2 name, commit nothing and render no index: the main loop does both.
6. State no bare figure: leave a count or a size out, or pin it on its line.

### Acceptance

Every listed record is folded or returned under `refused`, every sentence of item 2 is corrected or answered, and no section still states what a folded record replaced.

### Gates

None in the pass. The bar runs once, at the close.

### Non-goals

No code, no other spec, no record edited, and no change to a criterion no listed record or sentence names.

### Limitations

Items 5 and 6.
