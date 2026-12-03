**Serves:** research TOOL-dUnclaimedCitation-3
**Caused-by:** TOOL-dUnclaimedCitation-2

# Brief — dUnclaimedCitation: an arm reaches the `CLAIMS_KINDS` name test in `read_own_slug_homes`

## The prompt

> Build -3 now

— the owner, 2026-12-03, answering what should happen to the one medium the round-2 diff review of
TOOL-dUnclaimedCitation-2 confirmed.

## The brief

### Goal
The round-2 diff review
(`memory/builds/dUnclaimedCitation/reviews/2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2.md`,
`## Items`, MEDIUM 1) confirmed that no persistent arm reaches the `r.get("name") in CLAIMS_KINDS` term
TOOL-dUnclaimedCitation-2 added to `record_kinds.read_own_slug_homes`. Revert that term and every suite
stays green, though a `claims` line on a non-`log` row would then exempt that kind's foreign-slug anchors
from check 13 until the record-kinds red is fixed. This unit adds the arm that feeds the filter a row only
that term excludes, sees it red with the term dropped and green restored, and records the bug class.
TOOL-dUnclaimedCitation-2's spec is CLOSED and stays frozen; this unit is its correction on top.

### Items
1. One persistent arm reaches the name test: a row outside `CLAIMS_KINDS` (for example the `spec`
   row, home `memory/builds/*/spec/*.md`) carrying `claims = "own-slug"` contributes no own-slug home.
   The review names two sound homes: a unit assertion in `record_kinds.run_selftest`, or a corpus-ids
   self-test arm whose registry puts `claims` on the `spec` row and that still reports the `ARCH-tOne-1`
   collision. The spec writer picks one, with evidence, and states what the other would add.
2. The arm is seen red on the staged break that drops the name term, and green restored.
3. The class is recorded where no gate fits: the gotcha `filter-term-no-fixture-reaches`, a selector term
   added to a row filter with no arm feeding it a row that term alone excludes, with its map claim.

### Acceptance
- With the name term dropped from `read_own_slug_homes`, the new arm reds; restored, it reads green.
- The gotcha record exists under `memory/gotchas/` and `gotchas.py --for-diff` selects it for a diff
  touching `tools/memory-tree/record_kinds.py`.
- TOOL-dUnclaimedCitation-1's and -2's behaviour is unchanged: probe P2 over the 21 re-ground files
  (PINNED, `d44a3aa46`) still reads `files 21 foreign 318 claimed 0`, and
  `corpus_ids.py --check | grep -c 'is claimed by'` still prints 0.

### Gates
memory hygiene · record-kinds or corpus-ids selftest, whichever holds the arm · code record ·
brief-recorded; the held self-tests only on the owner's `slow suites:` opt-in.

### Non-goals
- No edit of TOOL-dUnclaimedCitation-1's or -2's spec, ledger or any dispatched record.
- No change to `read_own_slug_homes`, `check_row`, `CLAIMS_KINDS` or any other behaviour: this unit
  adds an arm and a gotcha record.
- No general gate over every row filter's terms.

### Limitations
- Shipped kit: the arm ships with the memory-tree kit and must hold on an adopter tree.
- No merge or push without the owner's ask; the dClosedLoop push is pending on local main.

### Reuse
- The `claims-on-spec` plant of `record_kinds.py` and the AC6 arms of the corpus-ids self-test,
  both from TOOL-dUnclaimedCitation-2 and -1.
- The gotcha records under `memory/gotchas/` and their map claims in `memory/map/features/`.

## Drawn from the session

The round-2 review's MEDIUM 1, with its Where, Fix and Left-shift gate, is the record this brief
condenses.

## Owner confirmation

Asked: the round-2 review confirmed one MEDIUM, that no arm reaches the `CLAIMS_KINDS` name test in
`read_own_slug_homes`. What should happen to it?
Answer: Build -3 now
