# TOOL-aMendedHold-13 — the policy guard's merge plants name two side builds by slugs the slug grammar admits

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 9

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `loop guard fixtures` dies on a traceback at its twenty-fourth plant of fifty-two, because
two plants write a change record under the fixture builds `tB1` and `tB2` and the record door
refuses a build slug that carries a digit. The two fixture builds take slugs the grammar admits, so
both plants run to their scenarios and the suite reaches the plants behind them.

## 2. Scope (IN)

- **S1** — `tools/loop/guard.py#run_guard_plant` names its two side builds `tBone` and `tBtwo`
  wherever it names `tB1` and `tB2` today: the README seed and the three `write_key_commit` calls.
  Observed by AC1, AC2 and AC3.
- **S2** — Nothing else of the suite moves: no scenario, no owed exit, no needle, and no row of
  `PLANTS` or of the `owed` table in `guard.py#run_selftest`. Observed by AC3.
- **S3** — The leg, run alone, reads every plant and prints more `PASS` lines than at the base.
  Observed by AC4.

## 3. Non-goals (OUT)

- No edit under `tools/memory-tree/`. The record door's refusal is correct, and section 4 says why.
- No rename of the git branches `b1` and `b2` the two plants check out. A branch name is not a build
  slug, and the `PLANTS` descriptions that name the branches keep their text.
- No change to the exceptions `guard.py#run_fixture` catches. A `ValueError` from a plant's own
  setup still ends the suite on a traceback, which is how this defect was loud.
- No speed-up of the leg, and no change to its ceiling in `tools/gate-legs.json`. Section 4 states
  the risk that the leg, once it reads all fifty-two plants, reaches that ceiling.
- A plant behind the twenty-fourth that reads red once the suite reaches it is a new reading. It is
  recorded and parked, and it is not fixed inside this unit.

## 4. Design

### The reading, diagnosed

The base run of this leg was killed at its ceiling on a loaded node and printed nothing, so it is no
reading of the suite. Build `aDietedBar` read the same leg `fail` in 160.6 s alone, in
`memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-alone.tsv`. The cause was read
directly on 2026-12-02, one plant at a time.

`python tools/loop/guard.py --fixture --plant push-merge-octopus` exits 1 on a traceback whose last
line is `ValueError: --build 'tB1' is not a build slug`. The plant `push-merge-unparseable-parent`
ends the same way. The plant `raise-admitted`, which writes its record under `tFix`, exits 0 with
both scenarios held.

The two plants give each branch a build of its own, so that two branches never add a change record
of one name (`tools/loop/guard.py@e17cb424e6b6:1020`). They seed three READMEs, for `tSide`, `tB1`
and `tB2` (`tools/loop/guard.py@e17cb424e6b6:1027`), and write records under `tB1` and `tB2`
through `guard.py#write_fixture_record` (`tools/loop/guard.py@e17cb424e6b6:1122`, `:1197` and
`:1199`). That function calls `tools/memory-tree/build_records.py#write_change`, and the door
beneath it refuses a build its `SLUG` pattern does not match
(`tools/memory-tree/build_records.py@588abac68a35:985`).

`SLUG` is the slug grammar's `BUILD_SLUG_RE` (`tools/memory-tree/build_records.py@588abac68a35:193`).
Every shape that grammar admits is a node letter followed by letters only: the frozen legacy shape
is `[<node>][A-Za-z]{2,}` (`tools/memory-tree/id_grammar.py@d5560e1d4a30:285`) and a minted word is
a capital and lower-case letters (`tools/memory-tree/id_grammar.py#render_slug_shape`). A probe of
`derive_slug_grammar` on 2026-12-02 read `tB1` and `tB2` refused by both `BUILD_SLUG_RE` and
`mint_re`, and `tSide`, `tFix`, `tBone` and `tBtwo` admitted by both.

The refusal arrived with commit 202a354a4, TOOL-dTotalRecall-5. Before it the door's pattern was
`^[A-Za-z0-9][A-Za-z0-9-]*$`, read from that commit's parent, which admits a digit. The two plants
are older: commits e50688f40, TOOL-dDeclaredLoop-59, and 6ff991964, TOOL-dDeclaredLoop-82.

`guard.py#run_fixture` catches `LookupError`, `LoopError`, `OSError` and `CalledProcessError`
(`tools/loop/guard.py@e17cb424e6b6:1517`). A `ValueError` is none of them, so it leaves
`tools/loop/loop_lib.py#run_selftest_cases` and ends the process. `push-merge-octopus` is the
twenty-fourth key of `PLANTS`, so the suite prints twenty-three case lines and no summary line.

### Product or suite

The defect is in the suite. TOOL-dTotalRecall-5 derived one slug grammar and pointed every slug
reader at it on purpose, and a door that refuses a name no grammar ever minted is that unit working.
The fixture kept two names from before the grammar. No adopter can hold a build named `tB1`, so the
plants were exercising a tree the product does not produce.

### The fix

Four lines of `run_guard_plant` change, each by one literal: `tB1` becomes `tBone` and `tB2` becomes
`tBtwo`. The slugs keep the fixture's node letter `t` and stay distinct from `tSide` and `tFix`, so
each branch still numbers its records under a build of its own.

The fix was probed on 2026-12-02 from a scratch script that compiled `guard.py` with those two
literals replaced, with no edit to the tree.

| Plant | Exit | Owed by `run_selftest` | Scenarios held |
|---|---|---|---|
| `push-merge-octopus` | 0 | 0 | 1 of 1 |
| `push-merge-unparseable-parent` | 1 | 1 | 2 of 2 |

Both exits and both counts are PINNED, measured 2026-12-02 on node `a`.

The twenty-eight plants behind `push-merge-octopus` were not read at the base by any run, apart from
`push-merge-unparseable-parent` above. Whether each holds is UNVERIFIED until the main loop runs the
leg alone.

**The ceiling risk.** The leg's ceiling is 300 s (PINNED). The `aDietedBar` run spent 160.6 s reaching its
twenty-fourth plant, so fifty-two plants at that rate is about 360 s: DERIVED, a straight
extrapolation from one run on a loaded node, and no measurement. If the fixed leg is killed at its
ceiling alone on a quiet node, the build's rule forbids raising the ceiling. The leg then goes on the
owner-decision record with both readings, and this unit's commit stands, because the plants it
repairs are observed by AC1 and AC2 without the leg.

No help page moves. No page under `help/` names a fixture build of this suite.

### Alternatives rejected

- Widening the record door's pattern to admit a digit again. That edits the grader so its own red
  goes away, and it reverses TOOL-dTotalRecall-5.
- Writing both branches' records under `tSide`. Two branches would then add a change record of one
  name, the conflict the comment at `tools/loop/guard.py@e17cb424e6b6:1020` says the three builds
  exist to avoid.
- Catching `ValueError` in `run_fixture`, so the plant reads `not run` and the suite goes on. The
  plant would stay red, and a setup error would become quieter than it is today.

### Files touched (estimate)

- `tools/loop/guard.py`

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/guard.py --fixture --plant push-merge-octopus` runs, it exits 0
  and prints `plant push-merge-octopus · 1 of 1 scenario(s) held · all held`.
  Red when: a side build's slug is one the grammar refuses, where the plant exits 1 on the traceback
  `is not a build slug`, the base reading.
  - `cost:` under a minute; one plant in one scratch repository.
- **AC2** — When `python tools/loop/guard.py --fixture --plant push-merge-unparseable-parent` runs,
  it exits 1 and prints `plant push-merge-unparseable-parent · 2 of 2 scenario(s) held · all held`.
  Red when: the plant prints `Traceback`, or a scenario line ends `MISSED`.
  - `cost:` under a minute.
- **AC3** — When `git diff --numstat 41554698f -- tools/loop/guard.py` runs, it prints `4`, `4` and
  the path, and `git grep -c -e tB1 -e tB2 -- tools/loop/guard.py` prints nothing.
  Red when: the diff moves a scenario, an owed exit or a needle, or one of the two old slugs remains.
  - `figure:` PINNED. The four lines are the ones section 4 cites, read 2026-12-02 at blob
    `e17cb424e6b6`.
- **AC4** — When the leg `loop guard fixtures` runs alone at the fix commit, it exits 0 and its
  summary line reads `52 case(s) · 0 failed`.
  Red when: any case line reads `FAIL`, or the process ends on a traceback before the summary line.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `cost:` near the leg's 300 s (PINNED) ceiling; the ceiling risk in section 4 says what a kill there owes.
  - `figure:` DERIVED. 52 is the length of `PLANTS`, and the base count of case lines is read from
    the base run's own log.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It owes exit 1 at the base and exit 0 at the fix commit, with no fewer `PASS`
lines than the base run printed. Both readings land under `build/`. The unit adds and moves no arm:
the two plants are red at the base and are the regression arm.

`loop guard fixtures`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

The seam is `tools/loop/guard.py#run_guard_plant` itself, and the grammar it must satisfy is
`tools/memory-tree/id_grammar.py#derive_slug_grammar`; the unit renames two literals and builds
nothing. `tools/codebase-map/reuse_lookup.py "a self-test plant writes a change record under a
fixture build slug"` ranked `write_record` of `build_records.py` and `SlugPattern` of
`id_grammar.py`, the door and the grammar this plant already goes through. Recall returned the
TOOL-dTotalRecall-5 spec brief, which lists the slug readers that unit re-pointed, and no earlier
sighting of this leg's traceback.

Recall terms used: slug grammar BUILD_SLUG_RE write_record fixture plant tFix guard termination
stale-build probe outcome route pending cycle
