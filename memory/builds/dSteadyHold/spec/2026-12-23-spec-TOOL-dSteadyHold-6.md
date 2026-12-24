# TOOL-dSteadyHold-6 — the runlog selftest green: every shaped class it renders is declared, the time classes included

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-aLevelledCopy-16

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 TOOL-dSteadyHold-11 |
| [2026-12-23-build-TOOL-dSteadyHold-6-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-6-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-6-deviation-19.md](../build/2026-12-23-build-TOOL-dSteadyHold-6-deviation-19.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-6-deviation-20.md](../build/2026-12-23-build-TOOL-dSteadyHold-6-deviation-20.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-6-deviation-21.md](../build/2026-12-23-build-TOOL-dSteadyHold-6-deviation-21.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-6-deviation-22.md](../build/2026-12-23-build-TOOL-dSteadyHold-6-deviation-22.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-6-deviation-23.md](../build/2026-12-23-build-TOOL-dSteadyHold-6-deviation-23.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-6-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-6-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-6-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-6-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-6-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-6-fold.md) | research | — |
| [2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md) | diff-review | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds three `record AC4` checks of the runlog selftest at dcfa9270.
`TOOL-dWellOiledMachine-32` S10 added three shaped classes for the Units `acts` table, `act-id`,
`harness-session` and `wall`, and the AC4 population arms were not moved with them. `wall` renders a
duration and is no declared time class. This unit declares it one and moves the arms to the schema.

## 2. Scope (IN)

The held-step log is `held_runlog_selftest.txt` under the build's scratch `jobs/` folder, read at
writing time. It holds three `FAIL` lines and no other red.

- **S1** — `wall` joins `RECORD_SCHEMA["time_classes"]` in `tools/runlog/record.py`, and
  `RECORD_SCHEMA["sources"]` gains the key `("Units", "acts", "wall")` with the source `git`. The
  wall is copied off a committed act record, so `git` is its source. `check_time_sources` then grades
  the slot both ways, as it grades every other. Observed by AC1.
- **S2** — The AC4 fixture in `tools/runlog/selftest.py` names one value of each of the three new
  classes, and its render passes an `acts` table of one row, so each value reaches the file. The row
  comes from one helper, `build_acts_table`, which this render, `render_staged` and
  `test_schema_acts_act_key` all call. Its session cell here is `FX_SID_B`, because `FX_SID` is one of the
  four intruders the same arm asserts reach the file nowhere. The arm
  `the fixture names one value of every shaped class` then reads the schema's class set. Observed by AC2.
- **S3** — The arm `record AC4 RED: a copy whose time_classes omits duration reds naming duration`
  builds its copy by taking `duration` out of the schema's own `time_classes`, never by typing
  `("utc",)`. Its want stays `["duration"]`. Observed by AC3.
- **S4** — `render_staged`, the render `test_record_time_population` grades, carries the same one-row
  `acts` table, so the population arm's slot check finds a token in the new `wall` slot. That row's
  wall is a rendered difference of two of the fixture's public times, since a wall is a git-sourced
  duration. `check_record_times`, which graded `utc` and `duration` tokens alone, gains a `wall` clause:
  a `wall` token that is the rendered wall form of no public difference is named. Without it a wall
  equal to no such difference would pass. Observed by AC4.

## 3. Non-goals (OUT)

- The `forbidden` shapes and the `harness-session` admission under `trace.identity = session`, which
  `TOOL-dWellOiledMachine-32` S10 decided.
- Narrowing the `wall` pattern so it cannot match a rendered duration such as `60s`.
- Every runlog arm the log prints green.

### Edges

none

## 4. Design

`RECORD_SCHEMA` in `tools/runlog/record.py@46a149e4b8a2` declares `"time_classes": ("utc", "duration")`
and, under `shaped`, `"wall": r"[0-9]{1,2}s|[0-9]{1,2}m[0-9]{2}s|[0-9]{1,9}h[0-9]{2}m"`. Its comment calls
the wall `a duration from the session's JSON result copied off its committed act record`. The AC4 rule
in `tools/runlog/selftest.py#check_time_classes` is that a shaped class matching a rendered public time,
or a difference of two, is a time class. `wall` matches `60s`, so by that rule it is one, as `duration` is.

Declaring it moves one population. `scan_time_slots` returns every slot of a time class, so the Units
`acts` table's `wall` column becomes a time slot, and `check_time_sources` refuses it until `sources`
names where it comes from. The acts table carries no `source` column, so the row-level source rule in
`check_record` does not reach it, and no rendered record's grading moves.

Two fixtures render records the class arms read: the AC4 fixture, and `render_staged` for
`test_record_time_population` (`selftest.py@b17104a7983f`, at `def render_staged`). Neither passes an
`acts` table today, so neither renders a `wall` token, and the slot check would find the new slot
empty. Both gain the one-row table `test_schema_acts_act_key` already renders, built by the helper S2
names. The fixture's class set and the RED copy are typed lists today, and each went stale the moment the
schema grew. S2 reads the set from the fixture's values against `sch["shaped"]` as it does now, with the
three values added. S3 derives its copy from the schema, so a later time class does not stale it.

### Files touched (estimate)

- `tools/runlog/record.py`
- `tools/runlog/selftest.py`
- `memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-6-1-acceptance-ledger.md`, the
  acceptance ledger that evidences a closed unit's criteria
- `memory/map/generated/symbols.json`, the codebase map's symbols, regenerated because the pass adds two
  functions to the suite and the pre-commit hook refuses a map that does not hold them

### Alternatives rejected

- Narrowing `wall` so it fails to match a bare seconds form. A wall under a minute renders as seconds
  (`render_wall`'s first form), so the narrowed pattern would refuse real values.
- Exempting `wall` in `check_time_classes`. That is the narrowing the AC4 arm exists to refuse.

## 5. Production-readiness checklist

- security — N/A: the forbidden-shape rules are unchanged; `wall` gains a declared source.
- perf / scale — N/A: one schema key and one tuple member.
- error / empty / loading states — N/A: no render path gains a state; one class joins a tuple.
- observability — a wall slot with no source now reds by name in `check_time_sources`.
- risks — a reader counting `time_classes` members; `scan_time_slots` and the leg read the tuple whole.
- testing — AC1 to AC4 are direct calls of the schema checks and the AC4 and population helpers.
- migration — N/A: no stored record changes, and landed records re-grade unchanged.
- user docs — N/A: the runlog README names `time_classes` and states that its members are the
  constants' own, never restated there.

## 6. Acceptance criteria

- **AC1** — When `rl_record.check_time_sources(rl_record.RECORD_SCHEMA)` runs, it returns `[]`, and
  `scan_time_slots` holds the key `("Units", "acts", "wall")`.
  Red when: `wall` is in `time_classes` and `sources` lacks its key.
- **AC2** — When `check_time_classes(sch, fx)` runs over the fixture `build_sentinel_model` returns, the
  one its arm passes, it returns `[]`. When `read_class_values` runs over the AC4 fixture's render, it
  holds a value of every class in `sch["shaped"]`.
  Red when: `wall` is taken out of `time_classes`, or the AC4 render passes no `acts` table.
- **AC3** — When the RED copy is built from `time_classes` minus `duration`, `check_time_classes` names
  `duration` alone.
  Red when: the copy is typed as `("utc",)` again.
- **AC4** — When `check_slots_rendered(sch, doc)` runs over the `doc` `render_staged` returns, it returns
  `[]`, and the population arm's token grading names no `wall` token.
  Red when: `render_staged` renders no `acts` row, or its wall equals no difference of two public times.

## 7. Gates

`runlog selftest` · `runlog record schema` · `memory hygiene` · `lexicon naming predicates` · `policy fixtures` · `recall floor` · `recall floor arms`

The close runs the bar once. The records in §4's files touched trip the guards of the last two legs. The
runlog selftest is a held suite: it runs only on the owner's typed `slow suites:`, and until then it is
named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.
- rev-2 · 2026-12-23 · §2 · §4 · §6 · §7 · the fold of `2026-12-23-prompt-TOOL-dSteadyHold-6-fold`, folding
  `2026-12-23-build-TOOL-dSteadyHold-6-deviation-19` (S4: `check_record_times` gains a `wall` clause),
  `2026-12-23-build-TOOL-dSteadyHold-6-deviation-20` (S2, and §4 with it: the act row carries `FX_SID_B`,
  through one `build_acts_table` helper), `2026-12-23-build-TOOL-dSteadyHold-6-deviation-21` (AC2: the
  check reads the population fixture, and the AC4 fixture is read through `read_class_values`),
  `2026-12-23-build-TOOL-dSteadyHold-6-deviation-22` (§4: the acceptance ledger joins Files touched) and
  `2026-12-23-build-TOOL-dSteadyHold-6-deviation-23` (§4: the codebase map's symbols join Files touched).
  §7 names the two recall-floor legs those paths trip.

## 10. Reuse audit

The seams are `RECORD_SCHEMA`'s `time_classes` and `sources`, and the AC4 fixture's render, which takes
an `acts` table as `test_schema_acts_act_key` passes one. Beyond them, no existing seam fits: the schema
is the one declaration every population reads.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
