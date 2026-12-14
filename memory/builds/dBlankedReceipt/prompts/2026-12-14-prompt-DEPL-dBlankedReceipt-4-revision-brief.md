# the revision of DEPL-dBlankedReceipt-4: round 2's MEDIUM and LOW findings join the batched minors unit

**Serves:** research DEPL-dBlankedReceipt-4
**Caused-by:** DEPL-dBlankedReceipt-3

## The prompt

The closing diff review of dBlankedReceipt, round 2, converged with no blocker and no high, and confirmed one MEDIUM item (ids 1, 2) and one LOW item (id 3) against DEPL-dBlankedReceipt-3's fix. Under M4 they join the one batched minors unit, DEPL-dBlankedReceipt-4, which is specced and not yet built. Revise its spec, and return.

## The brief

### Goal
REVISION: the closing diff review `memory/builds/dBlankedReceipt/reviews/2026-12-14-review-DEPL-dBlankedReceipt-3-closing-diff-round2.md` confirmed R2-M1 (ids 1, 2): the `govkit selftest` leg's guard in `tools/govkit/registry.toml`, widened by DEPL-dBlankedReceipt-3 to four catalog files, misses inputs of the new arm `check_descriptor_catalog_arms` (the plant fixture `tools/drift-audit/kit.toml`, `tools/run-gates/regen.py` and `tools/run-gates/product_tests.py` reached through `leg_factory.py`, and the `tools/lib` siblings `legacy_ledger.py` imports); and R2-L1 (id 3): two new comments in `tools/govkit/govkit.py` overstate the catalog join. Add both to the spec of DEPL-dBlankedReceipt-4 as new scope, new design steps and new acceptance criteria numbered past the existing ones, taking the record's class-level fixes (its skeptics judged the finders' fixes instance-only); widening the guard re-renders `tools/gate-legs.json` and re-stamps `memory/guides/SESSION-KICKOFF.md`'s `last-audit`, so its files touched name both. One rev bump and one section 9 line naming the review record by its file stem. Change no status, and no existing criterion's label or number. Read the review record's M1 and L1 sections whole.

### Items
1. R2-M1 (ids 1, 2) of the closing diff review round 2: the `govkit selftest` guard misses inputs of the catalog-join arm [planned DEPL-dBlankedReceipt-4]
2. R2-L1 (id 3) of the closing diff review round 2: two govkit.py comments misstate what the catalog join checks [planned DEPL-dBlankedReceipt-4]

### Acceptance
Definition of done:
- D1 `govkit apply` into a fixture target records both memory-tree files with role `seed`; after the kit's adopter blanks the ceilings, `tools/run-gates/check-receipt.py` exits 0. At the base the same fixture records `engine` and the check reds.
- D2 A fixture target whose receipt records the ceilings file `engine` with gov's sha256 while the copy on disk is blanked: after `govkit update` the receipt row reads `seed`, the file's bytes are unchanged, and `check-receipt.py` exits 0. At the base it stays red.
- D3 `govkit selfcheck` over the base tree reds naming each memory-tree rule's `path` key; over a planted rule spelling an unknown key in any declared table it reds naming the table and key; over the fixed tree it is green.
- D4 The three further keys the orientation probe found quoted by no reader — top-level `why_two_ids`, `[adopt] requires_config_first`, `[[files]] delegate` — are each declared with the reader that reads it, or removed; none is left undecided.
- D5 The descriptor key documentation in `WIRE-INTO-PROJECT.md` (and any `help/` page naming rule keys) is current; every touched kit's version is bumped.
- D7 A cited reader that is missing at the tool root or under a misspelled kit segment is reported `does not exist` and never counted ungraded; over gov the ungraded list is asserted empty; an undeclared table-valued key reports once; the comment states what the reader check proves; the owed writers grep is on record; the `govkit selftest` guard covers every file the catalog-join arm reads or loads, and govkit.py's catalog-join comments state what the join checks.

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
