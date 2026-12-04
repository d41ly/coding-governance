# TOOL-aMendedHold-22 — the charter-cap fixture measures a charter of its own, not this repository's

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 21

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `template size gate selftest` fails one arm, A25b, because its fixture copies this
repository's `AGENTS.md` as the charter to measure under a cap of 20480 bytes (PINNED), and that file has
grown to 24288. The fixture writes a charter of a size it chooses, so the arm reads the gate's own
answer to a cap inside `CODEX_MAX` and stops reading the size of a live file.

## 2. Scope (IN)

- **S1** — `build_cap_repo` in `tools/check-template-size.test.sh` writes the fixture's `AGENTS.md`
  with the suite's `mkfile` at 100 bytes (PINNED), in place of a copy of this repository's `AGENTS.md`.
  Observed by AC1 and AC2.
- **S2** — Arm A25b expects `100 / 20480 bytes`, the measurement and the cap together, where it
  expects `/ 20480 bytes` today. Observed by AC1 and AC2.
- **S3** — The four other arms on that fixture keep their owed exit and needle. Observed by AC3.
- **S4** — The leg, run alone, exits 0 with one more `arm ok` line than the base run printed.
  Observed by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/check-template-size.sh`. Its answer to an over-cap charter under `warn` is
  correct, and section 4 says why.
- No edit to `AGENTS.md`, its row in `tools/template-size-limits.txt`, or
  `tools/template-size-highwater.txt`. The brief rules out a charter change and a moved ceiling.
- The live charter's own size is not this unit's. Section 4 states the reading for the owner.
- No change to the fixture's cap of 20480 or to `CODEX_MAX`.
- No speed-up of the leg and no change to its row in `tools/gate-legs.json`.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 under the owner's `slow suites: all`. It exits 1 on one line:
`arm FAIL  A25b a charter cap of 20480 passes, the charter measured within it — expected to see:
/ 20480 bytes (PINNED)`. The exit the arm owes, 0, was met; the needle was not. The record is
`memory/builds/aMendedHold/build/2026-12-02-build-TOOL-aMendedHold-1-alone-base-lines.md`.

`build_cap_repo` copies this repository's `AGENTS.md` into the fixture
(`tools/check-template-size.test.sh@e8d5ce16a0a9:283`) and commits a policy file that sets the cap
and `enforce = "warn"`. Arm A25b builds it at 20480 and owes the gate's OK line
(`tools/check-template-size.test.sh@e8d5ce16a0a9:297`).

Under `warn` a subject over its cap prints `BUDGET WARN`
(`tools/check-template-size.sh@7a9d8d51ae49:437`), and a warned run exits 0 with no OK line
(`tools/check-template-size.sh@7a9d8d51ae49:529`). `AGENTS.md` measures 24288 bytes (PINNED) with carriage
returns stripped, at blob `3ed277e5ed4b`. So the gate warns, exits 0, and prints no `/ 20480
bytes`.

| Commit | `AGENTS.md` bytes | Against 20480 |
|---|---|---|
| 8221b660d, PLAY-dOrderedCharter-6, which wrote the arm | 19197 | under |
| 41554698f, this build's base | 24288 | 3808 over |

Both sizes are PINNED, measured 2026-12-03 by `git show <commit>:AGENTS.md | tr -d '\r' | wc -c`.

The reading was reproduced on 2026-12-03 over a scratch repository built as `build_cap_repo` builds
it. With the live charter the gate prints `BUDGET WARN — AGENTS.md · AGENTS.md · 24288 bytes (PINNED) over
20480` and exits 0.

### Product or suite

The defect is in the suite. The arm tests check 8: a cap at or under `CODEX_MAX` is admitted, and
the gate goes on to measure. The 20480 is a number the fixture chose, and no declaration of this
repository holds the charter to it. By copying a live file the fixture made its verdict depend on
how long this repository's charter is that day. The gate warning on a subject over its cap under
`warn` is the switch working as built.

### The fix

One clause of `build_cap_repo` changes: `tr -d '\r' < AGENTS.md > "$S2/AGENTS.md"` becomes `mkfile
100 "$S2/AGENTS.md"`. The comment above the function names "this repository's charter" and is
reworded. Arm A25b's needle becomes `100 / 20480 bytes`.

The arm asserts more than it did. Today's needle is met by any measurement under the cap; the new
one pins the bytes the gate measured as well.

The four other arms on the fixture refuse at check 8, which the gate reaches before it opens the
subject (`tools/check-template-size.sh@7a9d8d51ae49:379` against `:399`), so the charter's
contents cannot move them.

The fix was probed on 2026-12-03 over the scratch repository with a 100-byte charter.

| Cap | Charter | Exit | Line read |
|---|---|---|---|
| 20480 | this repository's | 0 | `BUDGET WARN`, no OK line |
| 20480 | 100 bytes (PINNED) | 0 | `template-size OK — AGENTS.md: 100 / 20480 bytes` |
| 40960 | 100 bytes (PINNED) | 1 | `check 8 FAILED`, naming `CODEX_MAX` |

All three readings are PINNED, measured 2026-12-03 on node `a`. Arms A25c and A25d, which set an
`enforce` value the reader refuses, were not probed and are UNVERIFIED until the main loop runs the
leg alone.

### A reading for the owner, outside this unit

`python tools/policy/budgets.py resolve AGENTS.md=default:49152` answers a cap of 23375 under
`warn`, and the charter measures 24288, so the live charter is 913 bytes (PINNED) over its declared cap.
PINNED, measured 2026-12-03. The leg `charter size` grades that, the brief rules out a charter
change and a moved ceiling, and nothing here touches either. It is stated so the reading is not
lost.

No help page moves. `help/size-caps.md` names no fixture of this suite.

### Alternatives rejected

- Raising the fixture's cap to `CODEX_MAX`. The live charter fits under it today, so the arm would
  pass and still read a live file's size; it would break again by a different number.
- Trimming `AGENTS.md` under 20480. The brief rules out a charter change, and the arm would hold
  the charter to a number no declaration states.
- Making the gate print its OK line on a warned breach. That is the grader edited so its own red
  goes away.

### Files touched (estimate)

- `tools/check-template-size.test.sh`

## 5. Acceptance criteria

- **AC1** — When `grep -c 'mkfile 100 "$S2/AGENTS.md"' tools/check-template-size.test.sh` runs, it
  prints `1`; `grep -c '< AGENTS.md' tools/check-template-size.test.sh` prints `0`; and `grep -c
  '"100 / 20480 bytes (PINNED)"' tools/check-template-size.test.sh` prints `1`.
  Red when: the fixture still copies the live charter, or A25b keeps the needle a warned run cannot
  be told from.
- **AC2** — When a scratch repository is built as the new `build_cap_repo` builds it at a cap of
  20480, and its copy of `check-template-size.sh` is run over its `AGENTS.md`, the gate exits 0 and
  prints `template-size OK — AGENTS.md: 100 / 20480 bytes`.
  Red when: the fixture's charter is over the cap, where the gate prints `BUDGET WARN` and no OK
  line, the base reading.
  - `fixture:` a scratch repository under `%TEMP%`, built by the pass; the tree holds none.
  - `cost:` under a minute.
- **AC3** — When the same fixture is built at a cap of 40960, the gate run of AC2 exits 1 and
  prints `the rendered charter's cap is not held inside the smallest harness's limit, CODEX_MAX`,
  and `git diff --numstat 41554698f -- tools/check-template-size.test.sh` prints at most `6` added
  and `6` removed lines.
  Red when: the synthetic charter changes what check 8 reads, or the diff moves another arm.
  - `figure:` PINNED. The clause is `tools/check-template-size.test.sh@e8d5ce16a0a9:283`, its
    comment the four lines from `:272`, and the needle `:297`, read 2026-12-03.
- **AC4** — When the leg `template size gate selftest` runs alone at the fix commit, it exits 0 and
  prints `PASS — check-template-size.test.sh: every arm held`.
  Red when: any line begins `arm FAIL`.
  - `permission:` the main loop runs the leg, under the owner's typed opt-in for this slow suite; a
    role agent runs no suite.
  - `figure:` DERIVED. The `arm ok` counts are read from the two runs' own logs.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It owes exit 1 at the base and exit 0 at the fix commit, with one more `arm
ok` line than the base run printed. Both readings land under `build/`. The unit adds and moves no
arm: A25b is red at the base and is the regression arm.

`template size gate selftest`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `build_cap_repo` of `tools/check-template-size.test.sh` and the suite's own `mkfile`,
which every other arm of the suite already uses to write a subject of a chosen size; the unit
points one fixture at that helper and builds nothing. `tools/codebase-map/reuse_lookup.py "a size
gate fixture measures a charter under a policy cap"` ranked the `fixture` helpers of three other
suites, none of which measures a file. Recall returned no earlier sighting of this
arm's failure.

Recall terms used: legacy_ledger dead-path waivers DELEGATES import_walk receipt CODEX_MAX charter
cap check-8 exit table RUNLOG_CLEAN refuse_wrong_shell policy-unrecorded bypass
