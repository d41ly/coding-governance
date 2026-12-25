# TOOL-dRedeemedHarness-4 — the run-log writer's suite reads the driver's exits, close, id grammar and legs as they are

**Status:** CLOSED · rev-2 · 2026-12-25 · node d · Tier-2 · base ecaffd7a · streams tooling · order 4 · closes TOOL-dCalibratedLens-55 · ratified 2026-12-24

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dRedeemedHarness-4-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dRedeemedHarness-4-1-acceptance-ledger.md) | journal | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-4-deviation-15.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-4-deviation-15.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-4-deviation-16.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-4-deviation-16.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-4-widen-2.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-4-widen-2.md) | widen | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md) | research | TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md) | diff-review | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |

<!-- /gen:spec-records -->

## 1. Goal

Four arms of `tools/unattended/runlog-writer.test.sh` red because the driver around them moved, and the
writer they grade is right. After this unit each of the four asks its question of the driver as it is,
and still reds on the defect it was written for.

## 2. Scope (IN)

- **S1** — The exit census of AC2 knows a subshell. An `exit` inside `( … )` or `$( … )` ends that
  subshell and never the driver, so it is reported as one and owes no clean-exit marker. Observed by
  AC1 and AC2.
- **S2** — `refuse_wrong_shell || exit 2` joins `EXEMPT_EXITS`, the exits that run before the trap
  exists. Observed by AC1.
- **S3** — AC3 signals a `--close` that has reached its bar. A new function, `build_closable_run`, gives
  the clone a record whose other Definition-of-Done items are met, and the call overrides three more.
  Observed by AC3 and AC4.
- **S4** — AC9 counts the manifest legs whose `argv` runs a suite of this kit, read as JSON. Observed by
  AC5.
- **S5** — AC13 takes the unit-id grammar from the library that owns it, and checks that `_ids_of` uses
  it. Observed by AC6.
- **S6** — The suite's header and the gotcha that names AC3 say what the arms now do. Observed by AC7.

## 3. Non-goals (OUT)

- No edit to `tools/unattended/unattended.sh` or `tools/unattended/lib-unattended.sh`. No arm found a
  defect of the writer.
- No marker inside the feed block of the library. It is a byte-identical copy of
  `tools/lib/gov-feed.sh`, and a marker there would mean nothing.
- The clone does not resolve the memory-tree kit at base. `TOOL-dRedeemedHarness-1` gives every fixture
  its sibling kits, this suite's included, and this unit adds no second way.
- No change to the suite's budget row or to the held job's bound.

### Edges

- **consumes-from** external — the suite's clone resolves the memory-tree kit's slug grammar. The
  build's first unit in order gives it that; without it every verb of the suite still refuses.
- **hands-off** external — the ask closes when `unattended runlog-writer selftest` is green on the daily
  held job at the default branch's tip. That run comes after the landing.

## 4. Design

### Evidence

The suite's log of run 51577803004 at `1142b3cb26` holds 45 `FAIL` lines. A scratch clone built as
`build_sandbox` builds it, with the memory-tree kit copied beside the driver, told on 2026-12-24 which of
them the missing grammar explains.

| Arm | Cause | Answered by |
|---|---|---|
| AC1, AC4, AC8, AC11, AC13's five unit and slug reads, CAP | the slug grammar does not answer | unit 1: in the probe each verb answered as the arm expects |
| AC7, two more python execs | the same: a grammar that does not answer is asked again at each reader | unit 1: in the probe the execs with the writer on and off were the same list |
| AC2 | six exits the census cannot place | S1 and S2 |
| AC3 | the bar is never started | S3 |
| AC9 | a leg's `guard` read as its command | S4 |
| AC13, the grammar | `_ids_of` no longer holds a literal | S5 |

The brief's lead was that AC3 follows the refused verbs. The probe disproved it: with the grammar
present the close still refused before the bar.

### AC2 — an exit inside a subshell (S1, S2)

Five of the six sites are in `tools/unattended/lib-unattended.sh#write_feed_lines`, whose body is one
`( … )`. Bash gives a subshell its own EXIT trap, and that block installs one, so the driver's trap never
sees those exits. The sixth is the driver's wrong-shell refusal at file scope, above the trap's install.

`scan_exit_sites` (`tools/unattended/runlog-writer.test.sh@27e1f022:497`) already tracks quotes, comments
and here-documents. It gains a stack:

- `(` pushes `1` where it follows `$` or stands at command position, and `0` for `((`, an array, a
  function's `()` and a process substitution's list.
- `case` at command position pushes `c`, and `esac` pops down to it. A `)` met with `c` on top closes a
  pattern and pops nothing; any other `)` pops one.
- A line that starts with `}` empties the stack, so a parenthesis the lexer misread in one function
  cannot hide an exit of the next.

The third field of a row becomes `s` where any entry of the stack is `1`, and stays `1` or `0` elsewhere.
`check_exit_rows` skips `1` and `s`. An exit the lexer cannot place reads as unmarked, so an error in the
stack reds the arm; the reset line bounds the one error that would pass.

The prototype over the driver and the library printed 47 exits: five in a subshell, five that are exempt
once S2 lands, and 37 marked. These counts are PINNED to 2026-12-24, and no arm holds them.

### AC3 — a close that reaches its bar (S3)

Since `TOOL-dLeanLanding-4` a close judges every other item first and starts no bar while one is unmet.
The arm's stub is that bar, so it never ran. `build_closable_run` writes the slug's run-state file with
`base:` and `anchor-sha:` at `origin/main`, `anchor-kind: default-branch`, `anchor-ref:`, `mode: slug`,
`keepalive-reaped: yes` and `parked-surfaced: yes`, and commits it, so HEAD stands past the base. The
fixture conf gains `LANDER="${RLW_LANDER:-}"`. The arm's call becomes:

```bash
RLW_LANDER="bash lander.sh" RLW_GATE_CMD="bash $WORK/stub.sh" bash "$KR/unattended.sh" --close "$SLUG" \
  --override build-complete --reason r --override closing-review-recorded --reason r \
  --override specs-audited --reason r
```

`lander.sh` is a name and no file: a close prints the lander and never runs it. The close writes nothing
before its bar answers, so the call killed in the TERM pass leaves the tree clean for the KILL pass. After
the arm the former record is committed back, because later arms read its phase.

The arm waits on the stub's own ready file as it does now, with one more way out of the wait: the driver
having exited. A close that refuses then fails the first check at once, where today it polls to its limit
twice.

Probed on 2026-12-24 in two fresh clones. TERM left two lines, the END `exit=unclean`, and the stub
alive. KILL left the START alone and the stub alive.

### AC9 — what a leg runs (S4)

The arm greps the whole manifest for `unattended/<name>.test.sh`. It now matches the `guard` of the leg
`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, which re-runs that leg
when the driver suite changes and runs no suite. A function, `measure_suite_legs <manifest>`, loads the
JSON through `$PY` and counts the legs whose `argv` holds such a path. The arm asserts 0 over the real
manifest, and 1 over a scratch copy with one leg planted.

### AC13 — the grammar's owner (S5)

`_ids_of` calls `load_slug_class` and greps `UNIT_ID_ERE`, so the arm's `sed` for a literal finds none.
The arm sources the clone's `lib-unattended.sh` in a subshell, where the suite's own `resolve_python` is
visible, calls `load_slug_class` and prints `UNIT_ID_ERE`. An empty answer stays a failure. A second
check reads that `_ids_of`'s line in the clone's driver greps `"$UNIT_ID_ERE"`, so a literal spelled
there again reds. The probe loop keeps the eight values it held at base and compares grep with the writer's `[[ =~ ]]`.

### Inventory

| Name | Cell | Home |
|---|---|---|
| `build_closable_run` | `sh.function` | `tools/unattended/runlog-writer.test.sh` |
| `measure_suite_legs` | `sh.function` | `tools/unattended/runlog-writer.test.sh` |

### Files touched (estimate)

- `tools/unattended/runlog-writer.test.sh`
- `memory/gotchas/trapped-signal-waits-for-the-foreground-child.md`
- `memory/project/shell-role.txt`
- `memory/project/untouched-long-blocks.txt`
- `memory/map/generated/symbols.json`
- `memory/builds/dRedeemedHarness/build/2026-12-25-build-TOOL-dRedeemedHarness-4-widen-2.md`
- `memory/builds/dRedeemedHarness/build/2026-12-24-build-TOOL-dRedeemedHarness-4-1-acceptance-ledger.md`
- `memory/builds/dRedeemedHarness/README.md`

The ledger row and its widen record move only if the suite's count rises above its row, and the widen door
dates and numbers its own record. A comment block a change touches may hold twelve lines, and S6 edits the
suite's header, so the header becomes five blocks of at most that and its row leaves the long-block ledger.
The symbol map lists every function and is rendered again. No path here is in the kickoff manifest's
`watch:` line.

### Alternatives rejected

- **Hold the close on an earlier child, the remote's read.** The arm's subject is the bar, the child a
  close waits on for hours.
- **Drop AC9.** The owner's ruling that these suites stay off the bar has no other reader here.

## 5. Production-readiness checklist

- security — N/A: a self-test over scratch clones; it writes nothing in the repository it lives in.
- perf / scale — AC3 stops waiting when the driver exits. The verbs now do their work instead of
  refusing, so the suite's time moves; the held job's reading sizes the budget row again if it must.
- error / empty / loading states — A manifest that does not parse, an empty grammar and a stub that
  never reported each fail their arm.
- observability — An unmarked exit is still named by file and line.
- risks — The lexer is not a shell parser. Its errors red the arm, but for a parenthesis left open
  inside one function, which could hide a later exit of that same function.
- testing — AC1 to AC7 by probe. The suite itself is held and is named owed.
- migration — N/A: the kit withholds this suite from adopters.
- user docs — N/A: no page under `help/` names this suite.

## 6. Acceptance criteria

Each probe lifts the named function out of `tools/unattended/runlog-writer.test.sh` by its `name() {` and
closing `}` lines and runs it from a scratch script.

- **AC1** — When `scan_exit_sites` runs over the driver and the library, every row whose third field is
  `0` is a line of `EXEMPT_EXITS`, each such line matches exactly one row, and every row whose third
  field is `s` lies inside `write_feed_lines`.
  Red when: the census still asks a marker of a subshell's exit, or exempts one that ends the driver.
- **AC2** — When it runs over copies with planted lines, it prints `0` for an `exit` in a verb body, in a
  library one-liner, in a `case` arm written `r)` or `(q)`, and after an array assignment on the same
  line; and `s` for one after a `case … esac` inside `( … )` and one inside `$( … )`.
  Red when: a pattern's `)` closes the subshell around it, or a driver exit reads as a subshell's.
- **AC3** — When a scratch clone holding `build_closable_run`'s record and the memory-tree kit runs the
  close of §4 with `RLW_GATE_CMD` set to a command that touches a file and exits 0, the file exists.
  Red when: an item other than the bar is unmet, so the close refuses first, as it does at base.
- **AC4** — When the same close waits on the stub and TERM is sent, the journal gains a START and an END
  whose `exit` is `unclean`, and the stub is alive after the driver is gone; when KILL is sent, it gains
  the START alone.
  Red when: a trap or a wait keeps the driver until the bar ends.
- **AC5** — When `measure_suite_legs` reads `tools/gate-legs.json`, it prints 0; over a scratch copy
  with one planted leg whose `argv` runs the kit's pass-tree suite, it prints 1.
  Red when: a `guard` counts as a command, or a planted leg does not.
- **AC6** — When the lifted AC13 lines read the grammar from the clone, the value is not empty, and grep
  and `[[ =~ ]]` give one verdict on each of the arm's eight probe values, `1` for
  `TOOL-dLoggedFlight-2`; over a driver copy whose `_ids_of` spells a literal, the second check fails.
  Red when: the arm reads no grammar, or every probe reads 0 and the join agrees about nothing.
- **AC7** — When `grep -n 'subshell' tools/unattended/runlog-writer.test.sh` runs, it names the AC2 line
  of the header and the scan's own comment, and `grep -n 'build_closable_run'
  memory/gotchas/trapped-signal-waits-for-the-foreground-child.md` names the Gate section.
  Red when: the prose still says that every exit carries the marker.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `lexicon naming predicates` · `shell hygiene (a loop fed by a command substitution)` · `shell hygiene (a fork spent on builtin work)` · `shell hygiene (a quoting hazard)` · `portability (shell lines only shrink)` · `recall floor` · `recall floor arms`

This unit owes one suite its run, `unattended runlog-writer selftest`, on the owner's typed opt-in or on
the daily held job. It is green only with unit 1's fixture change in the tree.

New arm: tools/unattended/runlog-writer.test.sh · covers AC2 · a subshell's exit after a `case`, planted in the library copy, beside a planted driver exit; at base the first is called unmarked · FLOOR_ASSERTIONS, plus 1
New arm: tools/unattended/runlog-writer.test.sh · covers AC5 · a manifest copy with one planted leg · FLOOR_ASSERTIONS, plus 1
New arm: tools/unattended/runlog-writer.test.sh · covers AC6 · `_ids_of` reading the library's grammar; a literal in a driver copy fails it · FLOOR_ASSERTIONS, plus 1

The floor is raised from the value found, 163 at base, since unit 1 edits this suite first.

## 8. Open questions

- **F1 — how does the census treat an exit inside a subshell?** Options: (a) the lexer tracks subshells
  and reports each such exit as one; (b) the five lines join a list of exempt texts; (c) the canonical
  feed block and its copies carry the marker. (b) reds again at the next subshell, and (c) writes a flag
  no trap reads into a shared block. Recommendation: (a).
  RESOLVED (agent, 2026-12-24, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F2 — how does AC3 get a running bar?** Options: (a) a record whose other items are met or
  overridden; (b) hold the close on a child it runs before the bar. (b) stops testing the bar, which is
  what the gotcha cites the arm for. Recommendation: (a).
  RESOLVED (agent, 2026-12-24, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-25 · §4 AC13, Files touched (estimate) · §6 AC6 · folds
  `2026-12-25-build-TOOL-dRedeemedHarness-4-deviation-15` and
  `2026-12-25-build-TOOL-dRedeemedHarness-4-deviation-16`: the grammar arm probes eight values, the suite's
  header is split into short comment blocks, and three more paths are written. No status, criterion label or
  criterion number moves.

## 10. Reuse audit

No reuse scout record names this unit. The seams are the suite's own: `scan_exit_sites`, whose quote and
here-document states the stack joins, `EXEMPT_EXITS`, and the record swap `check_cap_fit` already makes.
The grammar's seam is `tools/unattended/lib-unattended.sh#load_slug_class`. No existing seam fits the
closable record: `tools/unattended/unattended.test.sh` builds its own inside one suite and shares no file
with this one, and the unit-1 helper copies kits, not run state.

Recall terms used: `python tools/memory-recall/query.py "why does the run-log writer suite red on its exit census, its close signal arm and its manifest leg arm" --terms "runlog-writer clean-exit marker exit census subshell gov-feed close bar before gates-green xtrace exec gate-legs guard argv" --k 12`
