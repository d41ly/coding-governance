# Fold — aFittedClock: the deviation records into the specs

**Serves:** research TOOL-aFittedClock-1 PLAY-aFittedClock-2 DEPL-aFittedClock-3
**Caused-by:** DEPL-aFittedClock-3

## The prompt

> the spec writer folds it · the fold rewrites a section

— `build_records.py fold` over the six records, 2026-12-27

## The brief

### Goal

FOLD: bring the specs to what was built at e4c2a55daa, one rev bump each, each record named by its file stem in section 9.

### Items

1. **TOOL-aFittedClock-1** — deviations 1 and 2: §4's files touched, and S2 with §4's join, where a wired fragment is one whose
   pack row holds no `fragment` key or one equal to the receipt row's path. The limit of a later `apply` is stated.
2. **DEPL-aFittedClock-3** — deviations 1 to 4: §4's files touched, §7's arm, S2 with §4's reader and guards as built, and AC1,
   which names the files that come off and the one kind that does not, a file an adopter program wrote in an earlier run. The
   limit of a staged edit to a seed is stated.
3. **PLAY-aFittedClock-2** — no deviation record. Its pass also committed `memory/LIVE.md`, one line, which the pre-commit hook
   renders. Leave the spec as it is.

### Acceptance

- Each section a record's `Departs from` names says what the record's `After` says, and no criterion's label or number moves.
- The four spec-writer gates exit 0 over both specs. Where a file now listed trips the guard of a leg, §7 names that leg.

### Gates

The spec writer's four.

### Non-goals

- No status moves, no code, no new criterion.
