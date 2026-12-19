# the promotion of the closing review's MEDIUM and LOW findings: arm 3e's absent-kit skip narrowed, its unarmed branch armed, its comment corrected, the owed grep recorded

**Serves:** research DEPL-dBlankedReceipt-4
**Caused-by:** DEPL-dBlankedReceipt-2

## The prompt

The closing diff review of dBlankedReceipt, round 1, confirmed one MEDIUM item (ids 1, 4, 6) and three LOW items (ids 2, 5, 7). Under M4 they are promoted together as ONE batched unit. Spec that unit, and return.

## The brief

### Goal
PROMOTION: the closing diff review `memory/builds/dBlankedReceipt/reviews/2026-12-14-review-DEPL-dBlankedReceipt-2-closing-diff-round1.md` confirmed M1 (ids 1, 4, 6), L1 (id 2), L2 (id 5) and L3 (id 7). Spec one batched unit, DEPL-dBlankedReceipt-4, closing all four: M1, `check_descriptor_keys` skips a reader as absent-kit only when its kit is a known kit missing from this tree and no walked descriptor carries the key it is cited for, grading a misspelled kit segment or a missing tool-root file as `does not exist`, with selftest asserting the ungraded list empty over gov and two staged breaks; L1, an arm planting an undeclared key whose value is a table, expecting exactly one finding; L2, the `DESCRIPTOR_KEYS` comment corrected (or the declaring line excluded) for keys built from tuples; L3, the spec-2 owed `kit.toml` writers grep run and its command and result recorded in this unit's acceptance ledger. Read the review record's M1, L1, L2 and L3 sections whole; their Fix lines are the skeptic-judged fixes. This unit builds after DEPL-dBlankedReceipt-3, since both edit `tools/govkit/govkit.py` and `tools/govkit/selftest.py`.

### Items
1. M1 (ids 1, 4, 6): arm 3e's absent-kit skip passes a missing or misspelled reader with only a note [planned DEPL-dBlankedReceipt-4]
2. L1 (id 2): the undeclared-key `continue` has no arm that reaches it [planned DEPL-dBlankedReceipt-4]
3. L2 (id 5): the `DESCRIPTOR_KEYS` comment overstates the reader check for keys built from tuples [planned DEPL-dBlankedReceipt-4]
4. L3 (id 7): spec 2's UNVERIFIED writers-of-descriptor-keys grep was never recorded [planned DEPL-dBlankedReceipt-4]

### Acceptance
Definition of done:
- D1 `govkit apply` into a fixture target records both memory-tree files with role `seed`; after the kit's adopter blanks the ceilings, `tools/run-gates/check-receipt.py` exits 0. At the base the same fixture records `engine` and the check reds.
- D2 A fixture target whose receipt records the ceilings file `engine` with gov's sha256 while the copy on disk is blanked: after `govkit update` the receipt row reads `seed`, the file's bytes are unchanged, and `check-receipt.py` exits 0. At the base it stays red.
- D3 `govkit selfcheck` over the base tree reds naming each memory-tree rule's `path` key; over a planted rule spelling an unknown key in any declared table it reds naming the table and key; over the fixed tree it is green.
- D4 The three further keys the orientation probe found quoted by no reader — top-level `why_two_ids`, `[adopt] requires_config_first`, `[[files]] delegate` — are each declared with the reader that reads it, or removed; none is left undecided.
- D5 The descriptor key documentation in `WIRE-INTO-PROJECT.md` (and any `help/` page naming rule keys) is current; every touched kit's version is bumped.
- D7 A cited reader that is missing at the tool root or under a misspelled kit segment is reported `does not exist` and never counted ungraded; over gov the ungraded list is asserted empty; an undeclared table-valued key reports once; the comment states what the reader check proves; the owed writers grep is on record.

Testing criteria, each observed red on the base first, then green:
- T1 The D1 fixture, at base and after unit 1.
- T2 The D2 fixture, at base and after unit 1.
- T3 The D3 selfcheck runs, the base tree and a planted unknown key.
- T5 The D7 staged breaks, each observed red before the change and green after.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` green at the push boundary through `bash tools/push-main.sh`, and the suites of every kit touched run directly as each kit documents, outside any pass: `govkit selftest`, `govkit selfcheck`, `check-receipt.py --selftest`, the memory-tree hygiene suite. The held self-tests are not run (no `GATE_SELFTESTS=1`).

### Non-goals
- Any write into an adopter repository; an adopter heals through its own `govkit update`.
- govkit blanking values at install: the seed contract leaves the copy the target's, and the kit's adopter blanks it.
- `check-receipt.py`'s role scope, which already skips `seed` rows.
- The install semantics of any other kit beyond the keys its descriptor spells.

### Limitations
- Every unit edits a shipped kit, so every unit is Tier-2.
- The key sets are declared once in govkit and read by selfcheck; no second spelling of a key set anywhere.
- A receipt row's role changes only through `update`'s existing role re-resolution, extended if it does not already rewrite the row.

### Reuse
- The seams: `tools/govkit/govkit.py` `rule_sources` and `rule_relpath` (the `include` reader), `selfcheck` checks 3 and 3b (`ROLE_KINDS`, the role arm this extends to keys), `FORK_RULE_KEYS` (an existing declared key tuple), the apply writes channel's seed arm, `cmd_update`'s role re-resolution, `tools/run-gates/check-receipt.py` (skips `seed`), and `tools/memory-tree/adopt-memory-tree.sh`'s ceiling blank.
- Records: `TOOL-cMendedVintage-6` (the receipt-sync leg scoped to engine rows), `DEPL-dCarriedReceipt-7` and `DEPL-dCarriedReceipt-10` (the receipt's two identities and the role re-read from the rule on every run).
- Recall terms used: `files rule path include seed engine receipt sync selfcheck descriptor key`.
