# Fold 2 — aFittedClock: deviation 5 into the spec of unit 3

**Serves:** research DEPL-aFittedClock-3
**Caused-by:** DEPL-aFittedClock-3

## The prompt

> the spec writer folds it · the fold rewrites a section

— `build_records.py fold` over the record, 2026-12-27

## The brief

### Goal

FOLD: bring DEPL-aFittedClock-3 to what was built at eab994276d, one rev bump, the record named by its file stem in section 9.

### Items

1. **Deviation 5** — S3: `apply`'s own writes are its staged list alone, and `_pre_dirty` answers for `.gitattributes`. §4's table
   of own writes, the paragraph under it and §5's risk about a first `apply` over an edited `.gitattributes` follow from it, as
   does §7's arm, which gains the edited and the untracked case.
2. **AC1** still holds: the second uncommitted `apply` exits 0, since a receipt then claims the row. Its `Red when` line names
   `.gitattributes` in `apply`'s own writes, a term that is gone: say what reds it now.

### Acceptance

- Each section the record's `Departs from` names, and each that repeats the old rule, says what the record's `After` says.
- No criterion's label or number moves. The four spec-writer gates exit 0 over the spec.

### Gates

The spec writer's four.

### Non-goals

- No status moves, no code, no new criterion.
