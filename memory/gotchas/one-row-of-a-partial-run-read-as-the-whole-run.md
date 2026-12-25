---
name: one-row-of-a-partial-run-read-as-the-whole-run
description: a reader proves that a whole run covered a commit from one row that run left at it, so a scoped, dirty, moved or cut run reads as a full one and its missing parts go unsaid
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-23-review-TOOL-aQueuedLanding-1-diff-review-round1#H2
gate: memory-hygiene self-test
---

# One row proves its own part, never the run

## Symptom

A run writes one row for each part it finished. A reader asks whether the whole run judged a commit, and
answers yes when any row holds that commit's sha. A run that skipped parts, that ran on other content, or that
was cut before its end leaves such rows too. A part that did not finish has no row, or keeps an old one, so
nothing in the store shows what is missing. The reader then gives an all-clear for parts nobody ran.

## Where it bit

`write_owed_ask` in `tools/memory-tree/build_records.py` took the bar as judged at HEAD when any gate-ledger row
held HEAD's sha and its run id was no `pass-` or `pay-` one. Three more kinds of run leave such a row:

| Run | What its rows hide |
|---|---|
| a scoped run | each leg a guard skipped writes no row |
| a run on a dirty or moved tree | the sha is HEAD's, and the content that ran was not |
| a run its wall cut | each unfinished leg has no row, and the run's verdict is RED |

With no red row in the ledger, an override of the bar printed that no leg was red and filed no ask. The closing
review of 2026-12-23 found it from three findings, joined as its item H2.

The repair then read the run's closing record and asked only whether a finished verdict was there. A RED bar at
HEAD answered yes as a GREEN one did, so with no red row left the override again printed that no leg was red.
Round 2 of that review, item H1, names the two ways a RED bar leaves no red row: a later scoped run or a pass's
quick checks wrote over it, or the leg's worker died and no row was ever written.

## The fix

Read completeness from what the run itself says about the whole, never from the presence of a part:

- a mark on the row that the writer sets for a whole run alone, here field 7 of the ledger, `1` under
  `GATE_FULL` on a clean tree that did not move;
- the run's own closing record, here `gate-run/<run>/verdict`, with a finished verdict and no `wall_breach`.

Both are needed: the mark is written for a run the wall cut, and the closing record is written for a scoped
one. A missing record is no proof, so the answer is that the whole run is owed. A list of run ids to leave out
is the wrong fix, since it names only the partial runs its author knew.

A closing record is read for its verdict's value, not only for its presence. Collect the verdict of every whole run
that still has a row at the commit, and give the all-clear only where there is one and each is green. A run that was
not green owes the whole again, whatever the rows still show.

## Gated by

`tools/memory-tree/check-memory-hygiene.test.sh`, which runs the `override-reds` plant of
`tools/memory-tree/build_records.py` and asserts its case count. Five of its cases each hold one row at HEAD from a run
that was no whole bar, and five more hold a whole bar that was RED, its red row written over or never written.
Another reader of the ledger, or of another store written part by part, is not covered.

## What this does NOT say

- It coexists-with `carried-forward-row-read-as-current`: there an old row answers for today, and here a row that is
  current answers for its neighbours.
