# TOOL-aMendedHold-12 — the recall fixture declares the naive hit its eleventh question measures

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 13

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `recall floor arms` fails one arm of twenty-six: the served fixture audit reds because one
question's hand-kept `hits` value says the naive slice misses, and it hits today. The fixture
declares what the audit measures, so the arm is green. The leg's run time against its ceiling is a
second cause this unit does not own, which section 4 states with its evidence.

## 2. Scope (IN)

- **S1** — In `tools/memory-recall/recall-fixture.json`, the question whose `expected_ids` is
  `TOOL-aUnmannedHelm-9` declares `"naive_terms": true` under `hits`. Observed by AC1 and AC2.
- **S2** — Nothing else of the fixture moves: no question, no term list, no other `hits` value and
  no line of `_README`. Observed by AC2.
- **S3** — The leg's summary reads twenty-six arms green of twenty-six. Observed by AC3.

## 3. Non-goals (OUT)

- **The leg's ceiling is not closed by this unit.** The leg ran 323 s (PINNED) with no ceiling on a quiet
  node, against a ceiling of 300 s (PINNED), so it can read `timeout` with every arm green. Section 4 holds
  the readings. A raised ceiling needs the owner's approval, and a speed-up is a non-goal of this
  build.
- No edit to `tools/memory-recall/check-recall.py`. Its audit is the grader that reads red, and it
  is right.
- No edit to `tools/memory-recall/test_recall_floor.py`. The arm keeps owing exit 0 and figures not
  below the conf's record.
- No re-derivation of `RECALL_FLOOR` and no edit to `.memory-tree.conf`. The pin stays `0.86`, and
  its comment keeps the figures it dates to 2026-10-05. Section 4 states what that leaves.
- No change to any question's term lists, so that the naive slice is still written from the question
  alone.

## 4. Design

### The reading, diagnosed

The base run of this leg was killed at its ceiling and printed nothing, and so was the quiet-node
run of 2026-12-03. Run by its argv with no ceiling on 2026-12-03 at `8b0f2bda6`, as a measurement,
it exits 1 in 323 s (PINNED) and ends `25/26 arms green`. The failing arm is `--audit-fixture is green on
the served pin, h and R not below the conf's record`, which owes exit 0 and read 1 on this line:

```text
check-recall: AUDIT RED -- question 22 declares hits=False and measures True in slice naive_terms
```

The arm runs `check-recall.py --audit-fixture` over the real conf and the real corpus
(`tools/memory-recall/test_recall_floor.py@df3b7893383e:499`). That command was run directly on
2026-12-03 at `07aebd964`. It takes 81 s (PINNED), exits 1, and prints the same line and no other finding.
Its table reads `slice naive_terms: h=10 R=12` and `derivation: h=22 R=24`. PINNED, measured
2026-12-03 on node `a`.

Row 22 of the audit's table is the naive slice of the fixture's eleventh question, `why must an
adopter script refuse before it reads any configuration`, whose target is `TOOL-aUnmannedHelm-9`.
The fixture declares that slice a miss
(`tools/memory-recall/recall-fixture.json@15ff2939d077:103`). The audit reds on any declared value
that differs from the measured one, in either direction
(`tools/memory-recall/check-recall.py@93ab386b3506:463`).

The fixture's own `_README` says what the column is: `hits` records, per slice, whether the question
is answered at the pinned cell today, it is no input to the score, and the audit compares it with
the measurement so that it is documentation a gate keeps honest. The declarations were measured on
2026-10-05, when the naive slice read `h=9` (`.memory-tree.conf@8912ce2025d7:772`). The corpus the
floor grades is this repository's own tracked memory tree, which has grown since, and the naive
terms now reach the target in the first five. Which record moved the rank is UNVERIFIED.

### Product or suite

The defect is in the suite: one hand-kept declaration of the gov-only fixture, which the kit
withholds from adopters (`tools/memory-recall/kit.toml@d32d82e875f1:47`). Recall did not regress. The served path answers one more row than it did, and the
audit did what it exists to do when a declaration and a measurement part.

### The fix

One value changes, on the line of the eleventh question:

```json
"hits": {"terms": true, "naive_terms": true}
```

The arm then checks no less. The audit holds the new declaration in the other direction: if the
naive slice loses this hit again, the same line reds naming `hits=True and measures False`. The
arm's second half holds too, since the measured `h=22 R=24` is not below the conf's recorded
`h=21 R=24`.

The fix leaves the pin conservative. With `h=22` the one-retirement worst case is 21/23, 0.9130,
against a pin of `0.86` derived from 20/23. The conf's own comment says a pin left conservative
after the figures rise is noticed by no check. Raising it is a change to a merge-bar knob and is the
owner's call, so it is a line of this unit's return and not part of the fix.

No help page moves: no page under `help/` names the fixture's `hits` column.

### The second cause, which this unit leaves

| Reading | Where | Seconds | Ceiling |
|---|---|---|---|
| `fail`, alone | build `aDietedBar`, 2026-12-02 | 251.3 | 300 |
| `timeout`, alone, loaded node | this build's base run | 300.0 | 300 |
| `timeout`, alone, quiet node | 2026-12-03 at `8b0f2bda6` | 300.1 | 300 |
| exit 1, no ceiling, quiet node | 2026-12-03 at `8b0f2bda6` | 323 | none |

Each reading is PINNED to its run. The audit command alone is 81 s of the leg, and several arms run
it again over a filtered or planted corpus. The fix removes no run and adds none, so the leg's time
does not move. The build's rules put a leg that reaches its ceiling alone out of scope, forbid a
raised ceiling without the owner's approval, and name a speed-up a non-goal. So the ceiling reading
is a row of this build's owner-decision record, with the table above as its evidence.

### Alternatives rejected

- Rewriting the eleventh question's naive terms until the slice misses again. It writes a question
  from the result list, which the fixture's `_README` names as the rule the file exists to not
  break.
- Deleting the `hits` column or making the audit skip a hit that was declared a miss. Each is a
  loosened assertion.
- Raising the leg's ceiling, or raising the pin, inside this unit. Both are the owner's.

### Files touched (estimate)

- `tools/memory-recall/recall-fixture.json`

## 5. Acceptance criteria

- **AC1** — When `python tools/memory-recall/check-recall.py --audit-fixture` runs, it exits 0,
  prints no line opening `check-recall: AUDIT RED`, and prints `slice naive_terms: h=10 R=12`.
  Red when: any question's declared `hits` value differs from the measured one, the base reading of
  question 22.
  - `cost:` about 80 s (PINNED); the command extracts and ranks over the tracked corpus.
  - `fixture:` the corpus is this tree's tracked memory files at the fix commit, the specs this
    build adds among them. A hit that moves again between the spec and the fix is a new reading and
    goes back to the main loop.
  - `figure:` PINNED. `h=10 R=12` was measured 2026-12-03 at `07aebd964`.
- **AC2** — When `git diff --numstat 41554698f -- tools/memory-recall/recall-fixture.json` runs, it
  prints `1`, `1` and the path.
  Red when: the diff touches a term list, a question, or a second `hits` value.
  - `figure:` PINNED. The one line is `tools/memory-recall/recall-fixture.json@15ff2939d077:103`,
    read 2026-12-03.
- **AC3** — When the leg `recall floor arms` runs at the fix commit, its last line reads `26/26 arms
  green`, where the uncapped run at `8b0f2bda6` read `25/26 arms green`.
  Red when: any arm line opens `FAIL`.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `cost:` over 300 s (PINNED). The run that reads the summary line may have to be the leg's argv with no
    ceiling, as the measurement of 2026-12-03 was.
  - `fixture:` under its ceiling the leg can read `timeout` with every arm green, so this criterion
    reads the summary line and not the driver's status.
  - `figure:` DERIVED. 26 is the count the suite prints over its own arms.

## 6. Gates

The main loop observes the first leg below at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`, and records the reading under `build/`. It owes twenty-six green arms against
twenty-five. A `timeout` at the ceiling is the second cause section 4 states, and that reading goes
to the owner-decision record. The unit adds and moves no arm: the audit arm is red at the base and
is the regression arm.

`recall floor arms` · `recall floor` · `memory hygiene` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `tools/memory-recall/check-recall.py#check_audit`, which already measures every
declared `hits` value and names the question that disagrees; the unit corrects the one declaration
it names and builds nothing. `tools/codebase-map/reuse_lookup.py "the recall fixture's declared hits
column follows the measured hit"` ranked fixture writers of other kits and no second reader of the
column. Recall returned no record of an earlier `hits` correction.

Recall terms used: SlugPattern slug grammar tests enforces dossier gate-legs claim portability pack
canary SLUG_CLASS render recall fixture hits naive_terms
