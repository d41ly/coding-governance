# Fold — aSparedStart: the deviation records and the closing review's repairs into the three specs

**Serves:** research TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3
**Caused-by:** TOOL-aSparedStart-1

## The prompt

> the spec writer folds it · the fold rewrites a section

— `build_records.py fold` over the seven records, 2026-12-27

## The brief

### Goal

FOLD: bring the three specs to what was built at 63e263ceca, one rev bump each. Each record is named by its file stem in the
spec's revision log. The records are `memory/builds/aSparedStart/build/2026-12-27-build-TOOL-aSparedStart-1-deviation-1.md`,
its `-1-deviation-4.md`, `-2-deviation-2.md`, `-2-deviation-5.md`, `-2-deviation-6.md`, `-2-deviation-7.md` and `-3-deviation-3.md`.

### Items

1. **TOOL-aSparedStart-1** — deviations 1 and 4. The symbol map gains a row for the arm's helper, so the Inventory's sentence and
   the files touched change. The breaker's own fixture carries `needs-env` from the fragment and has the plant `wrong-env`:
   section 4 says so, the files touched gain `tools/runtime/breaker.py` and `tools/runtime/selftest.py`, and section 6 gains
   that `New arm:` line. The non-goal about `breaker-gate.js` stands.
2. **TOOL-aSparedStart-2** — deviations 2, 5, 6 and 7. The kept file is one per worktree and environment, through
   `readGrammarVars`. A sound value that is not kept removes the started item, only while the file still holds the one this
   call wrote, `pid` included, and a refused or absent read leaves it. The Data model, The read, the cost section, the
   Inventory, the second and third rejected alternatives, section 5 and what the arms do not check follow. AC2's `Red when` and
   its `New arm:` line take the loose branch of a second remote. Section 7 gains the arms for `refs/replace`, a refused read, two
   environments, a read that could not be kept, and a second call during a read whose landed ref moves. The floor is 83.
3. **TOOL-aSparedStart-3** — deviation 3: the printed seconds are cut to one decimal, never rounded up.

### Acceptance

- Each section a record's `Departs from` names, and each that repeats the old rule, says what the record's `After` says.
- No criterion's label or number moves. The four spec-writer gates exit 0 over each spec. Where a file now listed trips the
  guard of a leg, the leg line names that leg.

### Gates

The spec writer's four.

### Non-goals

- No status moves, no code, no new criterion.
