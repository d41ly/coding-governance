# TOOL-dFurnishedOrders-27 — every owner question the driver raises carries the run's window: `read_owner_question`, the one function its four callers ask the door through, hands it the run's session and lease start

**Status:** CLOSED · rev-5 · 2026-12-23 · node d · Tier-2 · base 5ff43572 · streams tooling · order 21 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-27-deviation-271.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-27-deviation-271.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-27-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-27-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-27-widen-38.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-27-widen-38.md) | widen | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-27-widen-39.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-27-widen-39.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-27-deviation-911.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-27-deviation-911.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-26-landed-door.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-26-landed-door.md) | research | TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-28 |
| [2026-10-26-review-TOOL-dFurnishedOrders-22-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dFurnishedOrders-22-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 20 unit specs
(`memory/builds/dFurnishedOrders/reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md`)
confirmed finding **id 19 at HIGH**, report item **H1**, of the class
`invariant-held-on-one-admission-path`. Ids 3 and 52 share that item and take
`TOOL-dFurnishedOrders-26` and `TOOL-dFurnishedOrders-28`.

The skeptic reproduced the defect on this run's own session: `scan_owner_turns` returned `owner typed`
first and only `keepalive` after it, so a FORKED `--dispatch` raised before the first fire takes
`TOOL-dFurnishedOrders-16` S4's `write_owner_hold` path and is refused for an owner who is not there;
with cron disabled, every raise of the run is. `TOOL-dFurnishedOrders-16`, landed CLOSED at
`7472e071f8`, asks the door through one function, `tools/unattended/unattended.sh#read_owner_question`,
which passes the kind and the build and no window. It has four callers: `verb_dispatch`'s FORKED case,
`check_phase_gates`' gated exit, `verb_park` and `render_park_clause`. The last two decide whether a run
may record its own pick, so without the window a `--park --pick` is refused, and a remedy names the form
with no pick, from a run's launch to its first keepalive fire.

This unit has that one function hand the door the run's session and its lease start, the window
`TOOL-dFurnishedOrders-26` reads, so all four callers get it. It repairs `TOOL-dFurnishedOrders-16` and
builds one step after it (order 21), after unit 26 by the dispatch's id sort.

## 2. Scope (IN)

- **S1** — The one reader, extended. `read_owner_question <kind> <slug>` in
  `tools/unattended/unattended.sh` keeps its arguments, its answer in `OQ_VALUE` and `OQ_SOURCE` and its
  status, and adds two flags to the door call it holds: `handoff.py owner-question --kind <kind>
  --build=<slug> --session=<sid> --since=<lease-utc>`. It reads both values itself, once the door
  resolved: the `session` and `lease-utc` lines under `## Run facts` of the build's `RUN.md`, the path by
  `tools/unattended/unattended.sh#runmd_of` from the slug, each line by
  `tools/unattended/unattended.sh#fact`, whose print goes to `/dev/null` and whose value is taken from
  `_fact`. No second function is minted. Observed by AC1 and AC2.
- **S2** — Every admission path. The four callers, `verb_dispatch`'s FORKED case, `check_phase_gates`,
  `verb_park` and `render_park_clause`, ask the door only through S1 and pass it the slug they already
  pass, so no driver path raises an owner question, or answers whether a pick is the run's, without the
  window. Observed by AC1 and AC2.
- **S3** — A run-state file without the window. A `lease-utc` or `session` line that is missing, empty
  or `absent` leaves the matching flag off, and S1 prints one line per such key on stderr,
  `owner question — no run window: <key> absent`, so the reader of the verb's output sees why unit 16's
  table answered. It is on stderr, as the function's landed NOTE is, for all four callers:
  `render_park_clause` prints a remedy on its stdout, which its own callers capture, and a line there
  would enter the remedy. `OQ_VALUE` and `OQ_SOURCE` never carry it, so no answer line and no hold row
  does. Observed by AC3.
- **S4** — The docs: `tools/unattended/VERBS.template.md`'s lines on the attending owner, under
  `--dispatch`, `--phase` and `--park`, say the door is asked with the run's lease start, rendered to
  `memory/guides/UNATTENDED-VERBS.md`. Observed by AC4.

## 3. Non-goals (OUT)

- The window itself and the door's `--since` flag: `TOOL-dFurnishedOrders-26`.
- What an unreadable turn answers inside the window: `TOOL-dFurnishedOrders-28`.
- `write_owner_hold`, the hold row and its release: unit 16 S4 and TOOL-dDeclaredLoop-31 S6, unchanged.
- The door's one other caller in code, `tools/runtime/owner_items.py#run_ask`: it is no driver path, it
  passes `--build` alone and it keeps unit 16's table.
- The unattended kit's self-test suites at landing: WAIVED by the build README's rule, their clean
  reading owed with PLAY-dClosedLoop-18; the arm of §7 is declared and observed at the close.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-16` — `read_owner_question`, the driver's one reader of the `owner-question` door, and its four callers, which S1 and S2 give the window (id 19)
- **consumes-from** `TOOL-dFurnishedOrders-26` — `--since`, the door flag S1 fills with the run's lease start (ids 3 and 19)
- **hands-off** `TOOL-dFurnishedOrders-37` — the failure outcome of the driver's one door reader and AC2's no-bypass scan, which unit 37 S20 and S22 settle (ids 32, 33 of the second audit)

## 4. Design

### The reader

```
read_owner_question <kind> <slug>
  resolve the roles kit                as landed: none -> the NOTE on stderr, OQ_VALUE=resolve, 0
  runmd_of <slug>
  fact session   -> --session=<sid>    (missing, empty or absent: no flag, one "no run window" line on stderr)
  fact lease-utc -> --since=<stamp>    (missing, empty or absent: no flag, one "no run window" line on stderr)
  python <roles kit>/handoff.py owner-question --kind <kind> --build=<slug> [--session=<sid>] [--since=<stamp>]
  OQ_VALUE, OQ_SOURCE and the status   as landed
```

Every caller reads the two values from one place, the run-state file of the slug it passes:

| Caller | Kind | The slug | What the answer decides |
|---|---|---|---|
| `verb_dispatch`, its FORKED case | `fork` | the verb's | whether the open F-items are held for the owner |
| `check_phase_gates` | `owner-gate` | its first argument, from `--phase` | whether the held tags are asked live |
| `verb_park` | `fork` | the verb's | whether `--pick` is admitted |
| `render_park_clause` | `fork` | its one argument, from `run_handoff`, `print_task_audit` or `check_handoff_override` | which `--park` form a remedy names |

The session is the run's, from its record, and not the one the verb runs in, so a verb typed in another
session still reads the run's own turns. The function moves the globals `_runmd` and `_fact`; no caller
reads either across the call, `check_phase_gates` calling `runmd_of` again after it.

### Why one reader

The invariant is that no owner question of a run reads the launch turn as presence. It is held where
the question is asked, and the driver asks for four callers today, with more to come as gates are added
(TOOL-dDeclaredLoop-19). `read_owner_question` is already the one place the door is called, so a fifth
caller inherits the window, and AC2 fails on a path that bypasses it.

### Inventory

Minted: the stderr line `owner question — no run window: <key> absent`. No function.

### Migration

None: no row changes shape; the door gains a flag it already validates.

### Rollout

Live at landing. The pass leaves `KIT_UNATTENDED_VERSION` in `tools/unattended/unattended.sh` as it found
it, and the lander mints the move.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`

### Alternatives rejected

- **Pass the window as arguments from each caller.** Four copies of one rule, the instance this
  finding's class names: the next caller written without it reads the launch turn again.
- **A second function around the landed one.** Two names for one door call, and a caller of the inner
  one would skip the window.
- **Export the window in the environment for the door to read.** A variable set once leaks into every
  child of the driver, and the door would read a value nobody passed it on its command line.

## 5. Production-readiness checklist

- security — no new write path; S1 reads two lines of the run-state file and passes them as
  argv, never through a shell string.
- perf / scale — one `fact` read per value for each question asked.
- error / empty / loading states — an absent value prints S3's line and the door answers by unit 16's
  table; a `lease-utc` the door refuses makes the reader return 1 with the door's words, which each caller
  already handles.
- observability — the door's source line names the window it read.
- risks — a run-state file whose `lease-utc` is later than the owner's real return would read that
  return as before the window; `lease-utc` moves only when a run takes or re-takes the lease, which is a
  turn of its own.
- testing — AC1 to AC4 by fixtures a pass builds; the arm of §7 at the close.
- migration — none.
- user docs — `memory/guides/UNATTENDED-VERBS.md` by S4; `help/roles.md` already states the driver's hold, and
  `TOOL-dFurnishedOrders-26` S4 gives it the window's rule.

## 6. Acceptance criteria

- **AC1** — When `bash tools/unattended/unattended.sh --dispatch <slug> --pass <unit> --writes <path>`
  runs in a scratch build whose unit has an open F-item and whose run-state file holds `session: S` and
  `lease-utc: T`, with the roles kit's `handoff.py` replaced by a stub that records its argv and answers
  `owner · stub`, the recorded argv holds `--kind fork`, `--build=<slug>`, `--session=S` and `--since=T`.
  Red when: a FORKED dispatch asks the door without the run's window.
  fixture: a scratch clone under `%TEMP%`, built by the pass, as unit 16's fixtures are.
- **AC2** — When `--phase` refuses a move past a gated exit in the AC1 fixture, the stub's recorded argv
  holds `--kind owner-gate`, `--session=S` and `--since=T`; when `--park <slug> --item q --reason r --pick
  x` runs there, and when `render_park_clause <slug>` runs from the sourced driver, each recorded argv
  holds `--kind fork`, `--session=S` and `--since=T`; and every line that
  `grep -n "owner-question --kind"` prints over `unattended.sh` in `tools/unattended/` lies inside
  `read_owner_question`'s body.
  Red when: a second path raises an owner question without the window.
- **AC3** — When the AC1 run-state file carries no `lease-utc` line, the dispatch prints
  `owner question — no run window: lease-utc absent` on stderr, the recorded argv holds no `--since`, and
  the decision row it writes does not hold `no run window`; `render_park_clause <slug>` over the same
  record prints that line on stderr and a clause on stdout that does not hold it.
  Red when: a missing window passes an empty flag the door refuses, is silent, or enters a remedy or a row.
- **AC4** — When `grep -n "lease start"` runs over `tools/unattended/VERBS.template.md` and its render
  `memory/guides/UNATTENDED-VERBS.md`, each prints the hold lines.
  Red when: the verbs guide still says the door reads the newest turn alone.

## 7. Gates

`unattended kit gate` · `unattended skill wiring` · `recall floor` · `recall floor arms` · `kit epoch (shipped bytes move, the version moves)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 · a stub door recording argv behind a FORKED dispatch and a gated phase, staged by calling the door inline in `check_phase_gates` without the window · none

## 8. Open questions

- **F1 — Where is the window attached?** Options: (a) inside `read_owner_question`, the function all four
  callers already ask the door through; (b) each caller, as arguments; (c) an environment variable. (b) is
  the one-admission-path class; (c) leaks to every child. RESOLVED (agent, 2026-12-23, delegated): (a),
  rung 3, the most feature-rich survivor, which also covers a later caller. options: (a) > (b) > (c) ·
  pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F2 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent, 2026-10-26,
  delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent `TOOL-dBoundRoles-39`
  §8 F1 records. widens: none · relaxes: none
- **F3 — What code does this unit extend?** `TOOL-dFurnishedOrders-16` landed CLOSED at `7472e071f8`,
  with TOOL-dBoundRoles-11 S6's FORKED case under it, and rev-4 is the re-grounding on both.
  `TOOL-dFurnishedOrders-26`, whose `--since` S1 fills, is unbuilt there and builds just before this unit.
  RESOLVED (agent, 2026-12-23, delegated): (a), the landed code, and the pass still stops this unit if the
  door has no `--since` then. options: (a) · pick: (a) · admitted-by: principle.p18. widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 20 unit specs, id 19
  (HIGH, item H1, shared with ids 3 and 52).
- rev-2 · 2026-10-26 · §3 · a hands-off edge to unit 37 (ids 32 and 33 of the second audit).
- rev-3 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, legs whose guard a Files touched path trips, as the spec-token checker named them at 7c685cecc; nothing else moved, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-15-reground-brief, no row of the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck naming this spec.
- rev-4 · 2026-12-23 · §1 §2 §3 §4 §5 §6 §7 §8 §10 · AC1 AC2 AC3 · the title too · re-grounded on unit 16 as landed at `7472e071f8`: the window goes into the landed `read_owner_question` and no helper is minted, its four callers are named where two were, the missing-window line goes to stderr so no remedy or row carries it, the door call carries `--build`, and code is cited by symbol; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-26-landed-door.
- rev-5 · 2026-12-23 · §4 Rollout · the pass moves no kit version line and the lander mints the move, as for `TOOL-dFurnishedOrders-26`, by its record `2026-12-23-build-TOOL-dFurnishedOrders-26-deviation-848`; nothing else moved.

## 10. Reuse audit

The seams extended: `tools/unattended/unattended.sh#read_owner_question`, the driver's one door call, and
its run-state reader `tools/unattended/unattended.sh#fact`, already used for `session` and `lease-utc` in
`tools/unattended/unattended.sh#check_keepalive_reaped`. `python
tools/codebase-map/reuse_lookup.py "pass the unattended run's lease start to a helper the driver
calls"` ranked `run`, `run_git`, `run_arms`, `extract_run_facts` (`tools/unattended/lib-unattended.sh`)
and `resolveLease` (`tools/unattended/run-lease.js`); `extract_run_facts` parses a whole record for the
status verbs and `resolveLease` serves the JS hooks, so `fact`, the driver's own one-key reader, is the
seam. The recall probe returned the audit's H1 text and TOOL-dBoundRoles-72, neither disagreeing with
source.

Recall terms used: `python tools/memory-recall/query.py "does the launch prompt of an unattended run
count as owner presence" --terms "attended owner turn typed keepalive launch prompt lease unattended
presence derive_attended hold"`
