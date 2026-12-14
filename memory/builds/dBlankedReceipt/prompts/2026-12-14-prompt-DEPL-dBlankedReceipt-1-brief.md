# Brief — dBlankedReceipt: a seed rule govkit reads, and a descriptor key govkit does not read refused

**Serves:** research DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2
**Caused-by:** DEPL-dBlankedReceipt-1

## The prompt

> Another session discovered a defect in `receipt sync`. Receipt sync checks that the governance kit files installed in Chadd still match the hashes the installer wrote into its receipt. One of the 281 files fails: tools/memory-tree/build-readme-slot-limits.txt.
>
> The file is right; the receipt is wrong. That file holds size limits for build READMEs, and on install it's meant to be blanked so each project sets its own. The memory-tree kit's install rule names the file with a path = key, which the coding-governance installer (govkit) doesn't read. So the receipt recorded coding-governance's own values, while the file on disk was correctly blanked.
>
> Ground in the problem and systemically fix it.

The prompt arrived as the `--prompt` value of `/unattended`.

## Placement

request: 9c8229d1847d
placed-utc: 2026-12-14T14:15:57Z
disposition: new
build: dBlankedReceipt
playbook: none
reason: The prompt asks for new two-unit work. memory-tree's seed rules spell path=, but govkit reads include. Selfcheck refuses no descriptor key it does not read. No live build holds this work.
evidence: memory/builds/dBlankedReceipt/prompts/2026-12-14-prompt-DEPL-dBlankedReceipt-1-brief.md:6-39; tools/memory-tree/kit.toml@2ef1a5d9:23-35; tools/govkit/govkit.py@3a0eeb2c:421-438; memory/LIVE.md:15-52
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
The memory-tree kit's two seed files install as `seed`, so receipt sync stops grading the ceilings an adopter blanks, and an adopter whose receipt already says `engine` heals at its next `govkit update`; and `govkit selfcheck` refuses any descriptor key its table does not declare, so the next unread key reds in gov before it ships.

### Items
1. `tools/memory-tree/build-readme-slot-limits.txt` reds receipt sync in an adopter because its `[[files]]` rule spells `path =`, which govkit does not read, so the kit's `**` rule installs it as engine; `build-readme-slot-highwater.txt` carries the same rule shape and is fixed alike [planned DEPL-dBlankedReceipt-1]
2. Systemically fix it: selfcheck grades a rule's `role` (check 3b) but no rule's keys, so an unread key ships silently; every descriptor table's keys become a declared set selfcheck enforces, and a `[[files]]` rule naming no source is refused [planned DEPL-dBlankedReceipt-2]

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

## Drawn from the session

none

## Owner confirmation

not asked — the brief draws on nothing outside the prompt
