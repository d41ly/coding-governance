**Serves:** research TOOL-aScoutedSeam-3

# Candidate tables and a `diverges` verdict — surfacing is not uptake, and an instrument costs where it cannot help

This record carries out brief 4 (`prompts/2026-10-19-prompt-TOOL-aScoutedSeam-3-brief-4.md`). It
tested two principles from `-3-3-agent-prompt-principles.md`, applied where the two unsolved tuning
cases pointed:

- **H1 (P2 on the candidate side):** a deterministic table of the tree's existing candidates, here
  field controls by value type, handed to the diff check.
- **H2 (P3 on the verdict set):** a `diverges` verdict, fed by a deterministic census of sibling
  value distributions and recurrence-ranked style recipes.

The instruments are `-3-5-candidates.py`, frozen at bb65d5922 before any held-out run. The visual set
`-3-4-visual-held-out-cases.json` was frozen at 5047b50a9, before the instruments existed.

## 1. Principle findings

### F1. P2 on the candidate side is BOUNDED: a table puts the seam in front of the agent, and the agent still does not take it

The instrument's own recall, measured with no agent (`-3-5-candidates.py surface`), is the
fraction of cases where a table names the primary seam:

| set | primary named by a table |
|---|---|
| tuning | 10 of 23 (all ten are package or core cases, none of the 13 gov cases) |
| first held-out | 0 of 12 |
| visual held-out | 4 of 7 |

On the visual set, the four cases with the primary in a table were taken up as follows:

| arm | surfaced primaries the arm turned into a covered primary |
|---|---|
| t1r (no table) | 2 of 4 |
| h1 (control table) | 2 of 4 |
| h2 (census and recipes) | 1 of 4 |
| h12 (both) | 1 of 4 |

So on held-out cases the table added nothing to uptake. The two cases every arm missed show why:

- **v01:** the control table listed the typed `Select`, and every arm still proposed the generic
  `Segmented`.
- **v04:** the recipe table listed the quiz status-card recipe, and every arm was drawn to another
  block's notice CSS instead.

A table turns lookup into a join only when the join key is also computed. Here the key is the unit's
value type, or the role a style plays. Handed a menu without the key, the model picks by salience.
The upgrade path is a deterministic pre-join: emit `unit → candidate` rows with the key filled in,
and ask the agent to confirm or refute each row (P7's shape), not to choose from a list.

On tuning, h1 solved c02, the case the table was built from (21 of 24 against t1r's 20). That is
circular and is not counted as evidence.

### F2. P3 on the verdict set is BOUNDED: a new verdict finds its class and costs elsewhere

`diverges` reached the class it names:
- tuning c11 (the account area's `wide` section among `normal` siblings): only h2 and h12 cover it;
- visual v03 (the stat ink tone): only h2 reaches the `NOTE_TONES` primary.

It also cut misleading output sharply:
- visual, wrong seams: t1r 8, h2 2, h12 3;
- tuning: t1r 23, h2 21, h12 15.

But h2 lost two visual primaries that t1r and h1 hold: v05 (the focus ring) and v07 (the hero bleed).
The net on the strict figure is 3 of 7 against 4 of 7. A verdict that opens a class pulls the agent's
budget toward that class. The census rows are vivid, and they crowd out the duplicate search that P1's
coverage rows were doing.

Read with F1, the vocabulary claim holds as stated in P3: a class with no verdict goes unreported.
The bound is that each verdict added is paid for in the attention the others get.

### F3. NEW — Gate an instrument by applicability; an instrument that cannot hold the seam only costs

On the first held-out set the tables named no primary (0 of 12). That set is code reuse: test
fixtures, resolvers and walkers. h12 still carried both instruments there:

| first held-out | primary | any-item | wrong |
|---|---|---|---|
| t1r | 11 of 12 | 11 of 12 | 10 |
| h12 | 9 of 12 | 10 of 12 | 15 |

h12 lost `gov-h-profiler-leg-manifest-reader` and `incms-h-auth-test-fixtures`, both of which t1r holds.
An instrument's rows are not free context. When its population cannot contain the seam, it only
displaces search. Attach a table only when a deterministic predicate says the unit is of its kind,
for example a diff touching a field schema or a stylesheet. Otherwise omit the block entirely; do
not send it empty.

### F4. NEW — Instruments do not add; combining two needs the gate in F3

h12 was never better than the better of h1 and h2 on any set:

| set | t1r | h1 | h2 | h12 |
|---|---|---|---|---|
| tuning (24) | 20 | 21 | 21 | 20 |
| first held-out (12) | 11 | — | — | 9 |
| visual (7) | 4 | 4 | 3 | 3 |

On tuning, h12 even lost c02, which h1 alone solves. Two instruments in one prompt compete for the
same budget. Run them as separate, gated steps whose findings are unioned (`-3-3` §5 step 5), not
stacked into one prompt.

### F5. NEW — A census compares by key and scope, never by position or by the whole tree

The census's false positives fell into two classes, logged during the runs:
- **Positional comparison:** argv element 0 was compared across siblings, so `python` against `bash`
  was flagged as a departure (`gov-h-profiler-guard-rule-copy`). Compare named keys, and compare an
  argv by its role, not its index.
- **Out-of-diff departures:** `plans.fields.prices` was flagged as a departure on four tuning cases
  the diff never touched. A census row must be scoped to keys the unit itself sets.

Both classes come from the lister, not the model, so they are fixable deterministically. A
recipe ranked by selector names missed 25 of the label's 30 copies (bb65d5922), so recipes are ranked
by recurrence of the declaration set, and a sibling family is defined by kind, not by name.

### F6. NEW — A review arm needs a verdict for "the diff already does this"

Judges marked, on every set, seams that tell the builder to do what the diff already did, such as
"use remotePanel" when the diff uses it. These made up most of the wrong seams in
c11, c08, c24, h06 and h09. The row contract has no slot for "conforms", so an agent that notices a
correct reuse has nowhere to put it except as a seam. Add `conforms` as an escape verdict beside
`not-a-unit` (P3), with the rule that only `duplicate`, `should-extend` and `diverges` produce seams.

This is TRANSFER from the judges' notes; no arm tested it.

### F7. NEW — A judge's structured output needs a coercing collector

Judges drifted from the schema in three ways:
- `primary` written as `"MUST"`, `"SHOULD"` or `null` instead of a boolean;
- `covered` holding the arm's own seam indices instead of ground-truth item ids (c18);
- the rubric's anchor overridden, with a missed primary scored 2 rather than 1 (c11, h07).

`judge-collect` in `-1-13-system.py` coerces the first. The second and third are visible only in the
prose, so the strict figure reads `primary` and never the score. Any flow step that grades
another step needs the same: a deterministic collector that coerces or refuses, and a headline
figure taken from the most constrained field.

### F8. NEW — The constrained field is stable across judge passes; the free fields are not

This pass re-judged three arms' unchanged replies, which the `-3-1` pass had already judged. The
other arms in each packet were different, and so were the label rotations.

| arm | cells judged twice | primary, first pass | primary, this pass | flips |
|---|---|---|---|---|
| t1r | 35 | 31 | 31 | 0 |
| m1cA | 23 | 15 | 15 | 0 |
| m1c | 12 | 8 | 8 | 0 |

The boolean `primary` did not flip once in 70 cells, whatever company the arm was judged in. So
one judge per case is enough for the strict figure. Scores and wrong-seam counts are not stable in
the same way: judges overrode anchors and split seams differently (F7). Read a gap in those as
direction, not size.

## 2. The judged table

One blind judge pass per case graded every arm, under labels rotated per case. The strict
figure is the judge's `primary`. The looser figure counts a case when any ground-truth item is
covered. Wrong is the count of seams the judge called misleading.

| set | arm | primary | any-item | wrong |
|---|---|---|---|---|
| tuning (24) | m1cA (orientation) | 16 | 19 | 125 |
| | t1r | 20 | 21 | 23 |
| | h1 | 21 | 21 | 12 |
| | h2 | 21 | 22 | 21 |
| | h12 | 20 | 21 | 15 |
| first held-out (12) | m1c (orientation) | 8 | 9 | 71 |
| | t1r | 11 | 11 | 10 |
| | h12 | 9 | 10 | 15 |
| visual (7) | m1cv (orientation) | 3 | 3 | 44 |
| | t1r | 4 | 5 | 8 |
| | h1 | 4 | 5 | 8 |
| | h2 | 3 | 3 | 2 |
| | h12 | 3 | 4 | 3 |

The system union (orientation plus each diff arm):
- tuning 22 to 23 of 24;
- first held-out 12 of 12 with t1r, 10 with h12;
- visual 4 of 7 for every arm.

Caveats:
- **The diff arms see 23 tuning cases, not 24.** c14 is a kickoff-point case with no diff, so it is judged
  for the orientation arm only.
- **h1 and h2 did not run on the first held-out set.** The tables surfaced none of its primaries, so the
  combined arm h12 stood in for both.
- **Orientation arms' wrong counts are not comparable** with the diff arms'. A plan judged against
  the diff that implemented it reads its own steps as "already done".
- **One run per arm.** The judge's strict figure is stable (F8), but each arm ran once, so a gap of 1 or 2
  cases is still run-to-run noise.

Visual per case:
- **Every arm:** v02 and v06 are covered by all, and v01 and v04 are missed by all (F1).
- **v03:** h2 only.
- **v05:** t1r, h1 and h12.
- **v07:** m1cv, t1r and h1.

## 3. What this changes in the workflow design

- **Keep the default diff check at t1r** (`-3-2`). Neither instrument beat it on a held-out set.
- **Run the census as its own gated step,** only when a deterministic predicate finds a new instance of
  a kind with five or more siblings in the diff. Its `diverges` rows union into the review findings.
- **Do not hand the control table to an agent as a menu.** Join it deterministically on the unit's value
  type, and send the joined rows for confirmation.
- **Add `conforms` to every review row contract** (F6).

## 4. Instruments and data

- **Cases:** `-1-3-cases.json` (tuning), `-1-13-held-out-cases.json`, `-3-4-visual-held-out-cases.json`.
- **Tables and arms:** `-3-5-candidates.py`. Its verbs are `surface` for the recall table in F1 and
  `render` for the arms.
- **Scoring:** `-1-13-system.py`.
  - `collect` takes the replies and `judge-collect` the verdicts.
  - `system` prints the per-arm `primary` and `any-item` lines.
- **Results:** `-1-5-results.json`.
  - Replies are under `h1@medium`, `h2@medium` and `h12@medium`.
  - This pass's verdicts are under `judge3`, keyed by arm, then case. `JUDGE_PASS=judge3` makes
    `judge-collect` and `system` use that key.
  - The `-3-1` pass's verdicts stay under `judge2`, unchanged.
- **Judge rubric:** `-1-10-judge-task.md`.
- **Handoffs:** each agent's prompt was rendered by `tools/roles/handoff.py`.
  - A scout's input was its arm's question, from `render` in `-3-5-candidates.py`.
  - A judge's input was its packet, from `packets` in `-1-13-system.py`.
  - This pass's 159 per-agent handoff files are not committed. Indexing them would take the
    DEPL-aScoutedSeam-1 spec's generated records index past the spec size ceiling.
