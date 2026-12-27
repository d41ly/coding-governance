# TOOL-dIndexedDesign-50 — unit 44's finder bookkeeping lands in unit 16's pass commit, so a `coverage: 'only'` run writes its record from that commit on

**Status:** CLOSED · rev-4 · 2026-12-26 · node d · Tier-2 · base 04fefcde · streams tooling · order 6 · advances TOOL-dIndexedDesign-17

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-50-deviation-501.md](../build/2026-10-28-build-TOOL-dIndexedDesign-50-deviation-501.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-26-build-TOOL-dIndexedDesign-35-compare.md](../build/2026-12-26-build-TOOL-dIndexedDesign-35-compare.md) | research | TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-44 |
| [2026-12-26-build-TOOL-dIndexedDesign-50-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-dIndexedDesign-50-1-acceptance-ledger.md) | log | — |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of units 39 to 46
(`memory/builds/dIndexedDesign/reviews/2026-10-28-review-TOOL-dIndexedDesign-39-spec-audit-round1.md`)
confirmed finding **id 3 at HIGH**, report item **H2**, the item's only id.
`tools/workflows/tier2-review.template.js` derives `findersRunning` from `LENS_KEYS` minus the skipped
lenses. Unit 35 S3 skips all five under `coverage: 'only'`, so `findersRunning` and `lensesDead` are both
0, and the all-dead return gives `deferred-platform` with `report: null`. As audited,
`TOOL-dIndexedDesign-44` fixed those counts at order 5, after unit 35 at order 4, and its Rollout admitted
that an `only` run wrote no record before them. Yet unit 35 AC3 requires that record to carry
`**Serves:** coverage-lens`, and, as audited, unit 38 S2 and AC2 required it committed after unit 35 and
before the next unit.

This unit takes the report's sound fix. Unit 44's S1 to S4 landed in unit 16's pass commit, `13ad8a5c35`,
beside `TOOL-dIndexedDesign-39` S1, the commit that first carries the coverage stage. Unit 44's §7 arm
landed there too, so unit 44 builds nothing: its criteria are observed over that harness, and it closes in a
records commit. This unit closes in one too, S1 having left it nothing to build. It repairs
`TOOL-dIndexedDesign-44` and takes order 6, one above unit 44's 5.

## 2. Scope (IN)

- **S1** — The co-landing, an act ahead of this unit's order. Unit 16's pass commit carries unit 44's S1
  to S4 beside unit 39 S1's landing of unit 35's S1 to S4: the finder slot under `COVERAGE_KEY` that
  carries the counts, the `find:coverage` dead label and the findings joined to `allFindings`, and
  `find-coverage.json`. The pass's
  `--dispatch` row already declares the three workflow files, which unit 39 S1 names. Its commit subject
  names `TOOL-dIndexedDesign-16` and this unit's id. Observed by AC1 and AC3.
- **S2** — Unit 44, at order 5, builds nothing: its §7 arm landed in unit 16's pass commit too, and its AC1
  to AC4 are observed at its close. The records commit that closes it rewrites none of S1 to S4. Observed
  by AC2.
- **S3** — Where the record and the reading sit, recorded. From unit 16's pass tip an `only` run returns
  `complete` and writes its record, which stub runs observe. The build's own reading, unit 38 S2's, runs
  after the landing, since the spawn guard refuses the edited harness until then (unit 38 §8 F5). Unit 44's
  Rollout and unit 38's Edges say both. Unit 44's acceptance ledger carries the note
  `TOOL-dIndexedDesign-50 S3` under AC2's answer, and unit 38's under AC2's answer. Observed by AC4.

## 3. Non-goals (OUT)

- The bookkeeping itself, the counts, label, join and durable file: `TOOL-dIndexedDesign-44`'s design,
  unchanged. This unit moves when they land.
- Whether the returned `lensesRun`, `lensesDead` and `agents` count the coverage agent: report id 22,
  LOW, in `TOOL-dIndexedDesign-53`.
- How the run passes the reading window: unit 38 §8 F1, the owner's, resolved, and §8 F5.
- The report's left-shift checklist entry. No clause of this build names it.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-16` — S8's `coverage` argument and `coverage-lens` binding, in whose pass commit S1 lands unit 44's bookkeeping (id 3)
- **consumes-from** `TOOL-dIndexedDesign-35` — S2 and S3's coverage stage and its `only` mode, and AC3, which S1 makes reachable at that unit's close (id 3)
- **consumes-from** `TOOL-dIndexedDesign-44` — S1 to S4, which S1 lands in unit 16's pass, and the Rollout sentence S3 records (id 3)
- **hands-off** `TOOL-dIndexedDesign-38` — S2's `coverage: 'only'` reading, which runs after the landing and whose record the harness can write once S1 lands (id 3)

## 4. Design

### Evidence

- `tools/workflows/tier2-review.template.js` derives `skippedLenses`, `runningLensKeys`, `lensesRunning`
  and, from the last, `findersRunning`. The all-dead return tests `lensesDead === findersRunning` and gives
  `report: null`. Read at `04fefcde5c`.
- `find:coverage` is spelled whole nowhere in that file: `renderLensStage` composes `find:<key>`. So AC1
  searches for unit 44's constant `COVERAGE_KEY`, the one name its S1 mints.
- `TOOL-dIndexedDesign-39` S1 already lands unit 35's S1 to S4 in unit 16's pass, so the stage and its
  counts can share that commit.
- `tools/unattended/unattended.sh#verb_dispatch` refuses a `--dispatch` whose `consumes-from` producer is
  neither CLOSED nor WONTDO. This unit takes no dispatch, and `memory/guides/UNATTENDED-VERBS.md`, "While
  it runs", asks the same of a unit closed with nothing left: each producer CLOSED first. This unit's
  producers sit at orders 3, 4 and 5, all before its own.

### Inventory

Minted: no identifier. One sequencing act and two ledger notes.

### Migration

None: S1 landed in the commit that first carries the coverage stage, so no `only` run met it without its counts.

### Rollout

S1 landed in unit 16's pass, order 3, and unit 16's and unit 44's Edges blocks name it. S2 is unit 44's
close, order 5. S3 and AC1 to AC4 are this unit's own close at order 6, beside `TOOL-dIndexedDesign-2` and
`TOOL-dIndexedDesign-45`. This unit takes no dispatch and writes only records, so it meets neither of their
write sets.

### Files touched (estimate)

- `tools/workflows/tier2-review.template.js`, `tools/workflows/tier2-review.js` its render by
  `check-protocol-parity.test.sh --render`: S1, in unit 16's pass
- `memory/builds/dIndexedDesign/build/`: S3's ledger notes and the recorded observations

### Alternatives rejected

- **Supersede unit 35 AC3's record clause and unit 38 S2 and AC2's window instead.** The report's second
  option. It gives up a criterion and a reading window to keep an ordering, and leaves an `only` run
  unable to record until unit 44's counts land.
- **Move unit 44 to order 4.** Units sharing an order still share no commit, so the coverage stage could
  still land before its counts.

## 5. Production-readiness checklist

- security — N/A: no new agent or write path; the bookkeeping is unit 44's.
- perf / scale — none.
- error / empty / loading states — from unit 16's pass tip a dead coverage agent defers and a live one
  under `only` records, as unit 44 states.
- observability — AC1's commit list names where the bookkeeping first landed.
- risks — unit 16's builder must read S1 from its Edges block. AC1 reads the commit, so a missed
  co-landing is visible at this unit's close.
- testing — AC1 and AC2 by `git`, AC3 by unit 35 AC3's own stub at the commit that closes that unit, AC4
  by a ledger grep.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — When `git log --reverse --format=%H -S "COVERAGE_KEY" <base>..HEAD -- tools/workflows/tier2-review.template.js`
  runs at this unit's close, its first line is unit 16's pass commit, and `git show` of that commit adds
  `COVERAGE_BRIEF` too.
  Red when: the finder slot first lands in a later commit than the coverage stage.
  figure: the list is DERIVED from the run's pinned BASE at this unit's close.
- **AC2** — When `git diff <p>^ <p> -- tools/workflows/tier2-review.template.js tools/workflows/tier2-review.js`
  runs for `<p>`, the records commit that closes unit 44, it prints nothing.
  Red when: the commit that closes unit 44 rewrites the template or the render.
- **AC3** — When unit 35 AC3's `node -e` stub run with `coverage: 'only'` evaluates
  `tools/workflows/tier2-review.js` in a worktree at the records commit that closes unit 35, which leaves the
  template and the render unchanged, with a coverage agent returning one finding, it returns
  `exit: 'complete'` and its synthesis prompt carries the binding line `**Serves:** coverage-lens` for the
  record that agent writes.
  Red when: it returns `deferred-platform`, or no synthesis runs and so no record is written.
- **AC4** — When `grep -n "TOOL-dIndexedDesign-50 S3"` runs over the acceptance ledgers of units 44 and
  38, it prints one note under each AC2 answer.
  Red when: a note is missing or stands as its own `- AC` line.
  permission: unit 38's note is read at the close, after unit 38's pass.

## 7. Gates

`tier2-review self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `verifier fan-out` · `review-join self-test` · `workflow script syntax` · `review-protocol parity (kit vs dogfood)` · `memory hygiene` · `recall floor` · `recall floor arms` · `spawn-guard self-test` · `policy fixtures` · `govkit selftest`

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, promoted from the round-1 spec audit of units 39 to 46, id 3
  (HIGH, item H2), on its sound fix, repairing TOOL-dIndexedDesign-44's Rollout and order.
- rev-2 · 2026-12-03 · §7 · the leg line gains `spawn-guard self-test`, `policy fixtures`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-3 · 2026-12-26 · §1 · S1, S3 · §3 Non-goals, Edges · §4 Evidence · AC1, AC3 · §7 · the all-dead return reads `findersRunning`, the dead label is composed and never spelled whole, so AC1 searches for unit 44's `COVERAGE_KEY`, the harness hands its binding line to the synthesis agent that writes the record, and the leg line gains `govkit selftest`; the coverage-only reading runs after the landing, as TOOL-dIndexedDesign-38 §8 F5 rules, so S3 records it apart from the capability S1 lands, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-4 · 2026-12-26 · title · §1 · S2 · §3 Edges · §4 Evidence, Migration, Rollout, Alternatives rejected · §5 · AC1, AC2, AC3 · unit 44's arm landed in unit 16's pass commit beside S1, so units 35 and 44 and this unit take no pass and close in records commits; AC2 and AC3 read the commits that close units 44 and 35, and AC2 reads the render beside the template, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-35-revision.

## 10. Reuse audit

The seam is the act-ahead form `TOOL-dIndexedDesign-39` S1 already uses for unit 35's stage in the same
commit, so no new sequencing mechanism is written. The probe
`python tools/codebase-map/reuse_lookup.py "land two units' changes in one pass commit so an unguarded leg is never red at a pass tip"`
(retired since by TOOL-dLinkedLibrary-3) ranked `legs`, `leg`, `units`, `changed` and `build_commit`. None is a co-landing seam, so no existing
seam fits beyond the act-ahead form.

Recall terms used: `python tools/memory-recall/query.py "how does a repair land before the pass whose criterion it makes reachable" --terms "repair unit order act ahead pass commit coverage only record deferred-platform lensesRunning finder counts"`
