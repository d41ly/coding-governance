# Reuse scout — dSummedRow

**Serves:** research TOOL-dSummedRow-1 TOOL-dSummedRow-2
**Caused-by:** TOOL-dSummedRow-1

The scout's return over one behaviour of TOOL-dSummedRow-1, the direction-keyed reconcile rule, audited at HEAD after it was built; copied from its return, the row contract trimmed to its verdicts.

outcome: seam

## Matches

Root for every path: `C:/projects/coding-governance/.claude/worktrees/nervous-volhard-d6db24/`.

- `tools/memory-tree/merge-rows.py#resolve_rows` — the per-key three-way decision for a key both sides changed — extended in place: the `ledger_arity` and `ledger_rule` keywords send the both-changed and both-added-differently branch to `resolve_ledger_row`, every other branch unchanged.
- `tools/lib/legacy_ledger.py#DIRECTIONS` — the closed direction vocabulary the rule is keyed on — `RECONCILE_RULES` keys on exactly those words, read through the kit-inline copy by `resolve_ledger_factory`, and `check_rule_table` holds the two in parity both ways.
- `tools/lib/legacy_ledger.py#parse_header` — the header's direction read — `merge` calls the factory's parser and never re-parses the header.
- `memory/map/features/memory-tree-merge-driver.md` seam `merge-rows.skeleton` — the plane split deciding which lines are keyed rows — reused unchanged; the rule acts after it.
- `tools/lib/legacy_ledger.py#_parse_rows` — a row's count field — partial: `read_row_count` re-parses the count field itself, a second reader of one field (the two-answers-to-one-question class); no defect at HEAD, since an unreadable count conflicts and a zero sum writes no row.

**Index:** b5d7aa4a

seam: tools/memory-tree/merge-rows.py

evidence:

### Rows (`<member id> · <evidence of search> · <verdict> · <one-line reason>`)

1. `legacy_ledger.py` DIRECTIONS · grep of DIRECTIONS across tools/; the canonical copy diffed against the memory-tree inline copy · seam · `RECONCILE_RULES` is keyed on it and `check_rule_table` holds the parity both ways.
2. `legacy_ledger.py` compare_counts · read it, its inline copy byte-identical, and its callers · none-fits · it grades a measured count against a declared one and never combines three counts; its exact-pin and cap semantics are what the rule table's rationale cites.
3. `merge-rows.py` resolve_rows · read with its call in `merge` · seam · the behaviour is one new branch inside its both-sides-changed arm, gated on `ledger_arity`.
4. `merge-rows.skeleton` dossier seam · grep for seams naming merge-rows or a ledger · seam · the ledger plane is a line-class predicate handed to `skeleton`.
5. `legacy_ledger._parse_rows` · read against `read_row_count` · undecided · private and file-oriented, and routing through it would read a zero count as unreadable; a design call for a later unit.
6. `ratchet.py` WIDEN_DIRECTIONS · read · none-fits · a widen-record direction subset, not a reconcile seam, and an ungraded outlier against DIRECTIONS.
