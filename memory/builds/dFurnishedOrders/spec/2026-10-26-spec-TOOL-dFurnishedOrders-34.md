# TOOL-dFurnishedOrders-34 — the posture read's failures named and bounded: a `lifecycle.py attendance` that fails, hangs or prints nothing, and a policy read that fails, each an unreadable posture with its cause

**Status:** CLOSED · rev-5 · 2026-12-23 · node d · Tier-2 · base 8c395e3c · streams tooling · order 22 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-34-deviation-341.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-34-deviation-341.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-34-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-34-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-34-widen-51.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-34-widen-51.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-34-deviation-916.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-34-deviation-916.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-33-landed-posture.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-33-landed-posture.md) | research | TOOL-dFurnishedOrders-33 |
| [2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-37 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-1 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-26-review-TOOL-dFurnishedOrders-22-spec-audit-round1.md`)
confirmed finding **id 30 at HIGH**, report item **H3**. Id 3 shares that item and takes
`TOOL-dFurnishedOrders-33`.

Id 30 is the failure envelope of the item: a posture read that fails or hangs needs a stated outcome, a
cause and a bound, or it holds a run's question or hangs its dispatch on a path no criterion observes.
Most of that envelope landed with units 16 and 28. At `241db4ba74`
`tools/roles/roles_lib.py#derive_attended` reads the value in force by one of two reads: with a `build`,
the runtime kit's `lifecycle.py attendance --build=<build>` through its inner `run_posture_reader`, under
`ATTENDANCE_BOUND`; with none, or with no runtime kit, `read_policy_setting`. It then takes what the value
adds from the loop kit's `[[attendance]]` rows, by `load_loop_lib` and `loop_lib.read_attendance`. Each
failure but one has a cause of its own.

This unit gives the last cause its words, an answer that is empty; it settles the bound, which
`TOOL-dFurnishedOrders-28` S3 left to the posture read alone; and it observes every cause through
`TOOL-dFurnishedOrders-33`'s row. It repairs `TOOL-dFurnishedOrders-28` and builds one step after it
(order 22), after unit 33 by the dispatch's id sort.

## 2. Scope (IN)

- **S1** — The causes. The posture half of `derive_attended` (`tools/roles/roles_lib.py`) is unreadable,
  each time with one `<why>` in the words of the §4 table. Held at `241db4ba74`, the pass owing the
  observation alone: `lifecycle.py attendance` exits non-zero, passes its bound, does not start, or
  prints nothing beside a stderr line; no policy kit answers; the key's read is refused; the value has no
  loop row. Left: the verb exits 0 and prints nothing on either stream. The landed function takes that
  for a value and answers `no [[attendance]] row of the loop definition declares`, naming no value. It
  answers `lifecycle.py attendance printed no value` instead, raised where the verb's answer is read,
  before the loop kit is asked. The absent loop kit is unit 33's cause. Observed by AC1.
- **S2** — The bound. Held: the `lifecycle.py attendance` run has stdin closed, its output captured and
  `ATTENDANCE_BOUND` over it, and expiry is an unreadable posture whose `<why>` names the bound. The
  constant keeps its name and its one reader, and its value, 120 seconds, PINNED 2026-12-23 by §8 F1.
  Left: its comment in `roles_lib.py` says that pin and why the figure stands above the verb's own bounded
  fetch, as `TURNS_BOUND`'s comment states its own. Observed by AC2.
- **S3** — One answer per cause. Held once unit 33 is built, since its S1 is one rule for every cause the
  posture's `except` takes and S1's new cause is raised inside it: inside a window each cause answers as
  unit 33's row decides; outside a window, unit 16's `unread` row. The pass owes the observation alone.
  Observed by AC1 and AC2.

## 3. Non-goals (OUT)

- The posture-unreadable row and the absent loop kit: `TOOL-dFurnishedOrders-33`.
- The turn half's causes and bound: `TOOL-dFurnishedOrders-28`.
- One bounded runner for every roles subprocess: the minors batch `TOOL-dFurnishedOrders-37`, for ids
  20 and 37, re-points this read through it.
- A bound on `read_policy_setting`, which every policy key of the kit is read through (§8 F4).
- The verb itself, `tools/runtime/lifecycle.py#resolve_attendance`, its fetch and that fetch's bound: the
  runtime kit's.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-28` — S3's split of the shared bound, which leaves `ATTENDANCE_BOUND` to the posture read alone, and the form of S2's causes, which S1 follows on the posture half (id 30)
- **consumes-from** `TOOL-dFurnishedOrders-33` — the posture-unreadable row inside a window, which each cause of S1 and S2 answers through (ids 3 and 30)
- **hands-off** `TOOL-dFurnishedOrders-37` — the bounded posture read, which unit 37 S12 re-points through `run_slot_reader` (id 20)
- **hands-off** `TOOL-dFurnishedOrders-42` — the posture read, whose encoding, descendant bound and runner unit 42 S14, S16 and S19 settle (ids 12, 21, 20 of the third audit)

## 4. Design

### The posture read, after this unit

```
posture half
  build given, runtime kit resolves    lifecycle.py attendance --build=<build>, ATTENDANCE_BOUND, stdin closed
  no build, or no runtime kit          read_policy_setting("attendance", root, with_default=True)
  then, over the value                 load_loop_lib, loop_lib.read_attendance -> what the value adds
```

### The causes of an unreadable posture

| Cause | `<why>` | At `241db4ba74` |
|---|---|---|
| the verb exits non-zero | `lifecycle.py: <its last stderr line, else its last stdout line>`, or `lifecycle.py: exit <n>` where it prints nothing | held |
| the bound passed | `lifecycle.py passed its 120 s bound` | held |
| the process did not start | `lifecycle.py did not run: <the error>` | held |
| exit 0, nothing on stdout, a stderr line | `lifecycle.py: <its last stderr line>` | held |
| exit 0, nothing on either stream | `lifecycle.py attendance printed no value` | left, S1 |
| no policy kit | `no policy kit answers attendance` | held |
| the key's read refused | `attendance — <the policy reader's refusal>` | held |
| a value with no loop row | `no [[attendance]] row of the loop definition declares <value>` | held |
| a loop definition its reader refuses | the loop kit's `LoopError` | held |
| no loop kit | unit 33 S2's | held |

An absent runtime kit is no cause: no override can stand without it, so the policy value is the value in
force.

### Why the bound stands above the fetch

`lifecycle.py attendance` fetches the override's ref before it answers. The unattended driver's
`observe_remote` bounds that fetch at `REMOTE_BOUND`, half of `ATTENDANCE_BOUND`, and a remote that does
not answer comes back as the verb's own refusal, which names the remote. A bound below that figure cuts a
slow remote's answer off, so a posture that could be read is not, and inside a window an unread posture is
away: a fork decided for an owner who had declared `ask-live`. A bound above it ends only a verb that is itself stuck.
The verb answered in under five seconds on three calls of node d, as the brief of rev-5 records, so the
bound is a backstop and no normal question waits on it.

### Inventory

Minted: the one `<why>` text the table marks left. No function, constant, flag or key.

### Migration

None: no answer is stored.

### Rollout

Live at landing. The pass leaves `KIT_ROLES_VERSION` in `tools/roles/roles_lib.py` as it found it, and the
lander mints the move.

### Files touched (estimate)

- `tools/roles/roles_lib.py`
- `tools/roles/adopt-roles.test.sh`

### Alternatives rejected

- **Leave the posture read unbounded.** A hung read hangs the dispatch that asked the door.
- **One bound for the two halves of the answer.** The turn read opens a local transcript and the posture
  read fetches from a remote, so a figure sized for the first misreads the second.

## 5. Production-readiness checklist

- security — no new write path; the subprocess reads stdin from nothing.
- perf / scale — `ATTENDANCE_BOUND` caps the verb for each owner question that names a build, and
  `TURNS_BOUND` caps the turn read after it.
- error / empty / loading states — each cause is named in the source, the empty answer by S1.
- observability — the door's line names the cause.
- risks — a remote that does not answer reads as an unreadable posture on every question, each after the
  fetch's own bound; the source carries the verb's refusal, which names it.
- testing — AC1 and AC2 by probes over stub `lifecycle.py` files; the arm of §7 at the close.
- migration — none.
- user docs — none beyond unit 33's paragraph, which names an unreadable posture.

## 6. Acceptance criteria

- **AC1** — When `python -c` calls the fixture's `roles_lib.derive_attended(root, build="tFix", since=T1)`
  over a stub `lifecycle.py` that in turn prints a refusal and exits 2, prints nothing and exits 0, prints
  a stderr line alone and exits 0, and prints a value no loop row declares, then once with
  `sys.executable` naming no file, and then calls it with no `build` in a fixture with no policy kit and
  with `read_policy_setting` made to raise, over a transcript whose only owner turn is before T1, each
  returns `False` and a source opening `away: unread since` T1 that names its cause in the words of the §4
  table, the silent verb's `printed no value`; without `since` each returns `True` and a source opening
  `unread:`.
  Red when: a failed posture read inside a run reads attended, one cause is answered two ways, or a
  silent verb reads as a value.
  fixture: a scratch git repository under `%TEMP%` holding copies of the roles, memory-tree, policy, loop
  and runlog kits, a stub `lifecycle.py` in a runtime kit folder beside them, and a transcripts root of
  its own.
- **AC2** — When the stub `lifecycle.py` sleeps for a minute and the process has set
  `roles_lib.ATTENDANCE_BOUND` to 1, the AC1 call with `build` and `since` returns before the stub would
  wake, `False`, and a source naming `lifecycle.py passed its 1 s bound`; with the constant as landed,
  which prints 120, a stub that sleeps two seconds past `TURNS_BOUND` and then prints `announce` returns
  `True` and the source `attendance=announce`.
  Red when: a hung posture read hangs the owner question, or a slow one reads as unreadable.

## 7. Gates

`roles catalogue` · `roles adopter self-test` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `spawn-guard self-test` · `unattended-build self-test`

New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC2 · stub `lifecycle.py` files that exit non-zero, print nothing, print a stderr line alone, print an undeclared value, sleep past a lowered bound and answer late inside the landed one, and a raising policy read, staged by reading the verb's empty answer as a value · none

## 8. Open questions

- **F1 — How long may the posture read take, and what becomes of `ATTENDANCE_BOUND`?** Options: (a) the
  constant kept as landed, for the posture read alone; (b) 10 seconds, unit 28's figure for `turns`,
  and rev-1's pick here; (c) 30 seconds, `tools/roles/handoff.py#CHECKER_BOUND_S`; (d) no bound. The verb
  fetches from the remote under `REMOTE_BOUND`, twice (c), so (b) and (c) each read a posture a slow
  remote would still answer as unread, which inside a window decides a question for an owner who declared
  presence; (d) can hang a dispatch. Under (a) a verb that is itself stuck costs each question the whole
  bound, and the source names it; the loop kit's own reader of the verb,
  `tools/loop/breakpoints.py#read_attendance_override`, runs it under the same figure. RESOLVED (agent,
  2026-12-23, delegated): (a), rung 3, the only option that neither misreads a slow remote nor hangs,
  PINNED 2026-12-23 by this choice and revisited when `REMOTE_BOUND` moves. It replaces the 10 that unit
  37 S12 names for this read. options: (a) > (c) > (b) > (d) · pick: (a) · admitted-by: principle.p18.
  widens: none · relaxes: none
- **F2 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent, 2026-10-26,
  delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent `TOOL-dBoundRoles-39`
  §8 F1 records. widens: none · relaxes: none
- **F3 — What code does this unit extend?** `TOOL-dFurnishedOrders-16` and `-28` are landed at
  `241db4ba74`, and rev-5 is the re-grounding on them. `TOOL-dFurnishedOrders-33`, whose row S3 answers
  through, is unbuilt there and builds before this unit. RESOLVED (agent, 2026-12-23, delegated): (a), the
  landed code, and the pass stops this unit if an unreadable posture still answers attended inside a
  window then. options: (a) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F4 — Is the policy read bounded here too?** With no `build` or no runtime kit the value comes from
  `read_policy_setting`, which runs `policy.py get` with no bound. Options: (a) no, left to the one runner
  unit 42 S19 puts every roles subprocess through; (b) a bound inside `read_policy_setting`; (c) one
  around the posture's call alone. The read is local git and no fetch, and the driver always names a
  build. (b) changes the read of every policy key, the shared runner §3 leaves to unit 37; (c) bounds
  nothing the question waits on, since the door reads `run.on-owner-question` through the same reader
  next. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor of veto 1 against §3. options:
  (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the spec audit of the round-1 promotions, id 30
  (HIGH, item H3, shared with id 3).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet(s) mirroring TOOL-dFurnishedOrders-42, promoted from the spec audit of the round-2 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `spawn-guard self-test` and `unattended-build self-test`, legs whose guard a Files touched path trips, as the spec-token checker named them at 7c685cecc; nothing else moved, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-15-reground-brief, no row of the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck naming this spec.
- rev-4 · 2026-12-04 · §3 Non-goals, §8 F3 · KICK-dKeptSession-17's `breakpoints.py` re-cited to the landed `tools/loop/breakpoints.py#main`, its wait dropped, by the brief 2026-12-04-prompt-TOOL-dFurnishedOrders-7-askfold-brief and the record 2026-12-04-build-TOOL-dFurnishedOrders-1-askfold, rows 15.
- rev-5 · 2026-12-23 · title §1 §2 §3 §4 §5 §6 §7 §8 §10 · AC1 AC2 · re-grounded on the posture read as landed at `241db4ba74`, `lifecycle.py attendance` or the policy read and no `breakpoints.py list`: S1 and a §4 table mark each cause held or left, the silent verb's alone left, the bound stays `ATTENDANCE_BOUND` as landed, above the verb's own fetch (F1), the policy read takes no bound here (F4), F3 names the landed code, and the lander mints the version; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-33-landed-posture.

## 10. Reuse audit

The seams extended: the posture half of `tools/roles/roles_lib.py#derive_attended`
(`TOOL-dFurnishedOrders-16` S1) and its inner `run_posture_reader`, which already closes stdin, captures
the output, takes the bound of its call (`TOOL-dFurnishedOrders-28` S3) and names a failed run. `python
tools/codebase-map/reuse_lookup.py "read the attendance posture and fail when the loop kit is absent"`, run
for rev-1, ranked `read`, `read_text`, `fail` and `absent`, none a posture reader, so no existing seam fits
beyond the ones named. The recall probe returned unit 28 and the audit's H3 text, neither disagreeing with
source.

Recall terms used: `python tools/memory-recall/query.py "what does an unreadable attendance posture
answer inside an unattended run" --terms "attendance posture breakpoints loop kit unread away window
since derive_attended hold stall"`
