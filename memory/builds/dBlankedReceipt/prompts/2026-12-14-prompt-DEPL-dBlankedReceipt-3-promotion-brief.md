# the promotion of the closing review's HIGH H1: the gate_leg key sets joined to the runner's own catalogs

**Serves:** research DEPL-dBlankedReceipt-3
**Caused-by:** DEPL-dBlankedReceipt-2

## The prompt

The closing diff review of dBlankedReceipt, round 1, confirmed one HIGH, H1. Under `review.follow-up after-high` it is fixed as its own unit before round 2 re-reviews the fix. Spec that unit, and return.

## The brief

### Goal
PROMOTION: the closing diff review `memory/builds/dBlankedReceipt/reviews/2026-12-14-review-DEPL-dBlankedReceipt-2-closing-diff-round1.md` confirmed H1 (id 3): `DESCRIPTOR_KEYS` in `tools/govkit/govkit.py` re-types the `gate_leg`, `gate_leg.gov`, `gate_leg.reads` and `gate_leg.gov.reads` key sets from the tree's current usage, narrower than what `tools/run-gates/leg_factory.py` reads (`READ_CLASSES` plus `paths` on both sides; `KEY_ORDER`/`LEG_KEYS` members such as `chunk`, `signature`, `impure`, `scope_of`, `level`; `unguarded_why`), so selfcheck arm 3e refuses keys the runner reads and tells the author to delete them. Spec one unit, DEPL-dBlankedReceipt-3, whose mechanism closes H1: the gate_leg key sets declared to cover every key the runner's own catalogs admit, with a join that reds when a reader catalog (`READ_CLASSES`, `KEY_ORDER`/`LEG_KEYS`, and the tuple-built tables' `STEP_KEYS`, `OUTCOME_PROBE_KEYS`, `FORK_RULE_KEYS`) holds a key `DESCRIPTOR_KEYS` does not declare for its table, and a staged break planting `reads = { paths = [...] }` that both leg_factory and arm 3e accept. Read the review record's H1 section whole; its Fix and Left-shift lines are the skeptic's corrected fix.

### Items
1. H1 (id 3) of the closing diff review round 1: the gate_leg key sets are re-typed from current usage, so arm 3e refuses keys leg_factory reads [planned DEPL-dBlankedReceipt-3]

### Acceptance
Definition of done:
- D1 `govkit apply` into a fixture target records both memory-tree files with role `seed`; after the kit's adopter blanks the ceilings, `tools/run-gates/check-receipt.py` exits 0. At the base the same fixture records `engine` and the check reds.
- D2 A fixture target whose receipt records the ceilings file `engine` with gov's sha256 while the copy on disk is blanked: after `govkit update` the receipt row reads `seed`, the file's bytes are unchanged, and `check-receipt.py` exits 0. At the base it stays red.
- D3 `govkit selfcheck` over the base tree reds naming each memory-tree rule's `path` key; over a planted rule spelling an unknown key in any declared table it reds naming the table and key; over the fixed tree it is green.
- D4 The three further keys the orientation probe found quoted by no reader — top-level `why_two_ids`, `[adopt] requires_config_first`, `[[files]] delegate` — are each declared with the reader that reads it, or removed; none is left undecided.
- D5 The descriptor key documentation in `WIRE-INTO-PROJECT.md` (and any `help/` page naming rule keys) is current; every touched kit's version is bumped.
- D6 `DESCRIPTOR_KEYS` declares, for each `gate_leg` table, every key `leg_factory.py` reads for it, and a selftest join reds when a reader's own key catalog holds a key `DESCRIPTOR_KEYS` does not declare for its table.

Testing criteria, each observed red on the base first, then green:
- T1 The D1 fixture, at base and after unit 1.
- T2 The D2 fixture, at base and after unit 1.
- T3 The D3 selfcheck runs, the base tree and a planted unknown key.
- T4 The D6 join, observed red with one catalog key removed from `DESCRIPTOR_KEYS`, and a planted `reads = { paths = [...] }` accepted by selfcheck.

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
