# the fold of DEPL-dBlankedReceipt-2's deviation records into its spec

**Serves:** research DEPL-dBlankedReceipt-2
**Caused-by:** DEPL-dBlankedReceipt-2

## The prompt

The pass of DEPL-dBlankedReceipt-2 committed five deviation records under `build.divergence: proceed-recorded`. Fold them into the unit's spec before the build's close, and return.

## The brief

### Goal
FOLD: the pass of DEPL-dBlankedReceipt-2 at `09ecc844e` committed five deviation records: `memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-2.md`, `memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-3.md`, `memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-4.md`, `memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-5.md` and `memory/builds/dBlankedReceipt/build/2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-6.md`. Fold them into the spec of DEPL-dBlankedReceipt-2: one rev bump, one section 9 line per record naming it by its file stem, and each section its `Departs from` names rewritten to agree with its `After`. Change no status and no criterion's label or number.

### Items
1. `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-2`, additive: `[config] owner` is read by no tool and is declared DOC_ONLY [planned DEPL-dBlankedReceipt-2]
2. `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-3`, editorial: the `[[command]]` table's reader is `tools/loop/factories.py`, so `regen.py` leaves the reader set and the count stays eleven [planned DEPL-dBlankedReceipt-2]
3. `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-4`, editorial: drive and ledger keys are spelled in DESCRIPTOR_KEYS and graded against their readers, not imported [planned DEPL-dBlankedReceipt-2]
4. `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-5`, loosening: a reader whose kit is absent from the tree is counted as ungraded, not graded [planned DEPL-dBlankedReceipt-2]
5. `2026-12-14-build-DEPL-dBlankedReceipt-2-deviation-6`, editorial: the five unattended renders under `memory/guides` carry the version marker too [planned DEPL-dBlankedReceipt-2]

### Acceptance
Definition of done:
- D1 `govkit apply` into a fixture target records both memory-tree files with role `seed`; after the kit's adopter blanks the ceilings, `tools/run-gates/check-receipt.py` exits 0. At the base the same fixture records `engine` and the check reds.
- D2 A fixture target whose receipt records the ceilings file `engine` with gov's sha256 while the copy on disk is blanked: after `govkit update` the receipt row reads `seed`, the file's bytes are unchanged, and `check-receipt.py` exits 0. At the base it stays red.
- D3 `govkit selfcheck` over the base tree reds naming each memory-tree rule's `path` key; over a planted rule spelling an unknown key in any declared table it reds naming the table and key; over the fixed tree it is green.
- D4 The three further keys the orientation probe found quoted by no reader — top-level `why_two_ids`, `[adopt] requires_config_first`, `[[files]] delegate` — are each declared with the reader that reads it, or removed; none is left undecided.
- D5 The descriptor key documentation in `WIRE-INTO-PROJECT.md` (and any `help/` page naming rule keys) is current; every touched kit's version is bumped.

Testing criteria, each observed red on the base first, then green:
- T1 The D1 fixture, at base and after unit 1.
- T2 The D2 fixture, at base and after unit 1.
- T3 The D3 selfcheck runs, the base tree and a planted unknown key.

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
