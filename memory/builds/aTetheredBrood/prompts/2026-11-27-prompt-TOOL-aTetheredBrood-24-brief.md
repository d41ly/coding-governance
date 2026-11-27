# Brief — TOOL-aTetheredBrood-24: the closing review of units 22 and 23, its mediums and its low

**Serves:** research TOOL-aTetheredBrood-24
**Caused-by:** TOOL-aTetheredBrood-24

## The prompt

The whole prompt is the record `2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md`; its passage this unit serves:

> - D3 The review of kill and refusal code has converged, with no open high or medium finding.

## The brief

### Goal
Close the four items of `reviews/2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1.md`, as the items state them. That review is the closing review of units 22 and 23: CONVERGED in round 1, no blocker, no high, five mediums and one low. The build's own review loop is terminal, so M4's severity rule promotes them all into this one unit.

### Items
1. Item 1, MEDIUM: `Fixture.check_verdicts`'s re-take guard `if any(p in verdicts for p in members): break` is vacuously false when `members` is empty. So an alive check handed `{}` goes to the re-take and can pass on a process that appears afterwards; before unit 23 it was red `no member`. Run the re-take only when the members handed in are not empty, so an empty hand stays red `no member` as before unit 23. Stage a `check_handoffs` row that hands `{}` and reds `no member`.
2. Item 2, MEDIUM: no `check_handoffs` row reaches the guard that keeps a judged member's verdict. Stage a row where the handed member is still listed at its start and judged, beside a newcomer that reads another verdict. The row passes on the member's verdict, and reds over a copy without the `any(...)` break.
3. Item 3, MEDIUM: the `check_handoffs` stub returns one list for both `read_members` and `oracle.read_members`. So a re-take that read the raw oracle, owners and skipped calls included, would stay green. Give the stub two lists: the oracle's, which also holds an owner or a skipped call, and the fixture's, which leaves them out. Stage a row that reds over a copy whose re-take reads the oracle's list.
4. Item 4, LOW: the re-take's start filter and its `REREADS` bound have no failing check. Stage a row for each: a handed pid listed again at a new start is judged as new; a newcomer that only appears after `REREADS` takes is not reached, and the row stays red. Each reds over a copy with its clause cut.
5. Left-shift: item 1's disposition names a new class, `vacuous-any-over-an-empty-input`. Item 1's row is its gate. Also record the class under `memory/gotchas/`, unless `vacuous-selector-empty-population` already states it, in which case extend that class's file with this instance.

### Acceptance
Each item has a criterion whose red case is its line above. Every new row reads its want over the landed file, and reds over the copy with its clause cut.

### Gates
The spec-format check; the `leak shapes (every leftover ends within its bound)` leg and the census selftest at the close.

### Non-goals
- Any change to `owner.py`, `read_settled`, or how any reader judges a row.
- Any shape row of `SHAPES`, or any bound or ceiling.
- Any other finding.
- Any other unit's spec, unit 23's included.

### Limitations
C1 to C9 of the build's prompt. A figure with a unit carries PINNED or DERIVED on its line.

### Reuse
`Fixture.check_verdicts` and `check_handoffs`, with its stub read and stub fixture; the review record's fixes.
