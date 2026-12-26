# PLAY-aStandingOrder-5 — round 2's repairs: the score restated, the plan redrawn on one rule, and every new figure given its source

**Status:** CLOSED · rev-2 · 2026-12-26 · node a · Tier-1 · base 04fefcde · streams playbook · records-only

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-1-acceptance-ledger.md) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-10-landing-load.py](../build/2026-12-26-build-PLAY-aStandingOrder-1-10-landing-load.py) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-11-landing-load-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-11-landing-load-output.txt) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-12-owner-turns.py](../build/2026-12-26-build-PLAY-aStandingOrder-1-12-owner-turns.py) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh](../build/2026-12-26-build-PLAY-aStandingOrder-1-13-counts.sh) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-14-counts-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-14-counts-output.txt) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-15-login-call.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-15-login-call.txt) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-16-door-probe-busy-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-16-door-probe-busy-output.txt) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv](../build/2026-12-26-build-PLAY-aStandingOrder-1-2-owner-turns.tsv) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-3-score.py](../build/2026-12-26-build-PLAY-aStandingOrder-1-3-score.py) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-4-door-probe.sh](../build/2026-12-26-build-PLAY-aStandingOrder-1-4-door-probe.sh) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-5-driver-probe.py](../build/2026-12-26-build-PLAY-aStandingOrder-1-5-driver-probe.py) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-7-score-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-7-score-output.txt) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-8-door-probe-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-8-door-probe-output.txt) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-9-driver-probe-output.txt](../build/2026-12-26-build-PLAY-aStandingOrder-1-9-driver-probe-output.txt) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-agent-ledger.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-agent-ledger.md) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-role-metrics.tsv](../build/2026-12-26-build-PLAY-aStandingOrder-1-role-metrics.tsv) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-build-PLAY-aStandingOrder-1-runlog-1305c508.md](../build/2026-12-26-build-PLAY-aStandingOrder-1-runlog-1305c508.md) | log | PLAY-aStandingOrder-1 |
| [2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round3.md](../reviews/2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round3.md) | diff-review | PLAY-aStandingOrder-1 |

<!-- /gen:spec-records -->

## 1. Goal

Repair the records of this build where rounds 2 and 3 of the closing review found them wrong. The repair is a unit
of its own because the fix-pass loop of `PLAY-aStandingOrder-1` ended on a wrong count: the main loop typed
the number of findings where `--fix-pass` asks for the criteria still red, which was none (`RUN.md`, its
`fix-pass` and `rescope` rows).

## 2. Scope (IN)

`<n>` is a file of `memory/builds/aStandingOrder/build/`, numbered as section 4 of unit 1's spec lists it.

- **S1** — File 2 reclassed. Stops made after a build had landed get a class of their own, `after-landing`,
  which no design answers. Four rows move from `landing` to `landing-and-red`, because a check stood red or
  a push exception was asked for. Rows 123, 124, 126, 134, 135 and 137 move to `after-landing` as well.
  Observed by AC1.
- **S2** — File 3 also prints the designs with half of the attended landing stops struck out, then half of
  the attended next-step ones. File 7 is printed again from it. Observed by AC1.
- **S3** — Files 13 and 14 print the size of each build the report compares and the first and last stop of
  each session, and call the time after an allowed stop what it is, work included. Observed by AC3.
- **S4** — File 6 restated over the new classes. Its first build is eight units under one rule: every build
  opens as a run, and attendance adds pause points to it. An attended build is held before a landing only
  under `confirm-steps` and `confirm-acts`, which already do so, and the plan builds no landing gate.
  Observed by AC2.
- **S5** — The acceptance ledger of unit 1 and `BACKLOG.md` restated to match. Observed by AC3.

## 3. Non-goals (OUT)

- Any fix to a kit, hook, gate leg, Skill, charter line or policy key. The limits of unit 1 hold here.
- Any edit to unit 1's spec. Its rev-3 already carries the spec's part of items M8, M10 and L4.
- Any change to file 1. A losing condition is not moved after a score.
- Records for the bug classes the review named. They lie outside this folder and are filed as `PLAY-aStandingOrder-4`.

### Edges

- **consumes-from** `PLAY-aStandingOrder-1` — the report, the classed turns and the instruments this unit repairs

## 4. Design

The two reviews are `memory/builds/aStandingOrder/reviews/2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round2.md`
and `memory/builds/aStandingOrder/reviews/2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round3.md`. The
repairs of each stood in the tree, uncommitted, when this spec was written or revised for it. So the spec
states what they must satisfy and is no plan made before them.

The order matters once: file 2 first, then files 3 and 7, then file 6, because each quotes the one before.
A unit number below is a row of the first build in section 5 of file 6, as that table stands after round 3.

### Round 2's items

| Item | What repairs it | Where |
|---|---|---|
| H1 | a refused opening may be repaired before a run record exists, by content and not by position | 6, unit 5 |
| H2, M2 | today's rule on the audit ask stands, and no reader is widened | 6, unit 2 |
| H3 | the folder exists before the attend command is printed, and the new run is held | 6, unit 3 |
| M1 | outside the new folder, only bytes equal to the renderers' output are admitted | 6, unit 1 |
| M3, M4 | one rule for every value of `attendance`: the build opens as a run | 6, the rule above the unit table |
| M5 | the push has its file and its red case | 6, unit 5 |
| M6 | the class `after-landing` | 2, 3, 7 and 6 |
| M7 | the rows where a red stood | 2, 3, 7 and 6 |
| M8 | the order of the designs with half of a class struck out | 3, 7, and section 4 of 6 |
| M9 | the span named as work included | 13, 14 and 6 |
| M10 | the ledger names the two paths outside the folder | the acceptance ledger |
| M11 | a terminal-only command that stores the login value, and the warning until it exists | 6, second build |
| L1 | the red case is one session, six refusals, a commit, then a stop | 6, unit 8 |
| L2 | the stops left over, by class, summing to the remainder | 6, "What the plan does not fix" |
| L3 | the ask counts only the stops in sessions with no run record | `BACKLOG.md` |
| L4 | the background-task case said to be tried on aSharedAnswer alone | 6, the replay |
| L5 | the build sizes and the session span printed and cited | 13, 14 and 6 |

### Round 3's items

| Item | What repairs it | Where |
|---|---|---|
| H1 | the printed command carries `--value confirm-steps`, and a landing pause is promised for the two confirm values alone | 6, unit 3, unit 4 and "Done means" |
| M1 | the pause that `--close` already makes is named, and no second gate is planned | 6, unit 4 |
| M2 | the hold's whole sequence, and its end only by the owner's attend record | 6, unit 3 |
| M3 | an attended pause is released only under the owner's proof, and the leak until then is stated | 6, unit 3 and "What could go wrong" |
| M4 | a finished run record counts as none, and a landed build is re-opened by the same command | 6, unit 2 and unit 5 |
| M5 | a merge of the default branch is judged only by what it changes against that branch | 6, unit 5 |
| M6 | the command is printed with the path of the run's own worktree | 6, unit 3 |
| M7 | rows 134, 135 and 137 in `after-landing`, and the scores restated | 2, 7, 6 and `BACKLOG.md` |
| M8 | rows 123, 124 and 126 in `after-landing`, and AC1 says what its command proves | 2, 7, 6 and AC1 |
| M9 | a spec-audit line is written where the build's own prompt asks for the audit, and otherwise the ask is said not to be taken | 6, unit 2 |

### Files touched (estimate)

`memory/builds/aStandingOrder/build/` · `memory/builds/aStandingOrder/BACKLOG.md` · `memory/LIVE.md` · `memory/backlog/PLAY.md`

## 5. Acceptance criteria

`B` stands for `memory/builds/aStandingOrder/build/2026-12-26-build-PLAY-aStandingOrder-1`.

- **AC1** — When `python B-3-score.py | tr -d '\r' | diff - B-7-score-output.txt` runs, it prints nothing. The
  output holds an `after-landing` class that no design is credited with, and the two struck-out orders. The
  command proves only that file 7 follows files 2 and 3. Whether a class is right is read by hand, against
  the session's last message.
  Red when: file 2 or 3 moved and file 7 was not printed again, or a design is credited with a stop made
  after the landing.
- **AC2** — When section 4 of `B-6-report.md` is read beside file 7, the stops and percentages of each row of
  the designs table equal the first block of design lines. In section 5 each of the eight units of the first
  build has its place in the order, its files and the case seen red first, and no unit reads attendance as
  "no run". A pause before a landing is promised for `confirm-steps` and `confirm-acts` alone.
  Red when: a figure of the table differs from file 7, a unit lacks one of the three, two units decide by
  different rules whether a build opens as a run, or a pause before a landing is promised under `announce`.
- **AC3** — When the item headings that `grep -E '^### [HML][0-9]+ '` prints from the two reviews of section 4
  are walked, each item is on one row of its round's table there, and the file that row names holds the repair.
  An item left unrepaired is filed as an ask in `memory/builds/aStandingOrder/BACKLOG.md`.
  Red when: an item has no row, or its file still holds the text the item quotes as wrong, with no ask filed.

## 6. Gates

`memory hygiene` · `record-kinds` · `writing practice (records and units)` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms`

No arm is added or moved.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-26 · S1 · S4 · §4 · AC1 · AC2 · AC3 · folded
  `2026-12-26-review-PLAY-aStandingOrder-1-diff-review-round3`: six more rows in `after-landing`; the first
  build is eight units, and only the two confirm values hold a landing; a table for round 3's items, with the
  unit numbers of round 2's moved to match; AC1 says what its command proves.
