# TOOL-dFurnishedOrders-56 — the guard arm's cases show which guard was graded: each landed case cuts one row of the list it hands over and names the one path lost, so no map from path to covering row is returned

**Status:** CLOSED · rev-3 · 2026-12-24 · node d · Tier-2 · base 5647189e · streams tooling · order 30 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-56-deviation-561.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-56-deviation-561.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-56-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-56-1-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-56-deviation-932.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-56-deviation-932.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-53-landed-guard.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-53-landed-guard.md) | research | TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-59 |
| [2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-58 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-6 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-50-spec-audit-round1.md`)
confirmed finding **id 25 at HIGH**, report item **H1**. Item H1 merges ids 3, 18 and 25. Each takes
its own unit: id 3 is `TOOL-dFurnishedOrders-54` and id 18 is `TOOL-dFurnishedOrders-55`.

As audited, `TOOL-dFurnishedOrders-52` AC6 graded the arm over a guard copy whose process-monitor row has no
trailing slash. The real guard and that copy give the same verdict, so the criterion could not tell which one was
read. The fix asks for an observation that the copy's rows were graded, and a staged break that reds when gov's
own guard is read instead.

The code at `27ef06cc6e` gives both. `derive_guard_misses` of `tools/govkit/selftest.py` takes the guard as an
argument, and the arm's landed cases hand it copies whose answer differs from the real guard's. This unit, one
step after unit 52 (order 30), observes that, and settles that no returned map is needed.

## 2. Scope (IN)

Each item is read against `27ef06cc6e`, where unit 52 is landed. "Held" means the item stands there, so the
pass owes its observation alone. S1 is settled with no code, S2 and S3 are held, and nothing is left to build.

- **S1** — No map from path to covering row is returned. Settled with no code (§8 F1). The `[dFO-48 AC6]` case
  over the guard without the process-monitor home's row names `tools/process-monitor/` alone. The slashless case of
  `[dFO-52 AC6]` differs from it by one row, `{prefix}/process-monitor`, and names nothing. So that row is what
  covered the home, in the copy's own spelling, which is all the map would have said. The pass owes that
  observation alone. Observed by AC1.
- **S2** — The arm's verdict and output are unchanged. Held; the pass owes its observation alone, since it writes
  no code. `check_selftest_guard_inputs` returns nothing, and its one caller, `main`, reads nothing. Observed by
  AC2.
- **S3** — The staged break reds. Held; the pass owes its observation alone. With `derive_guard_misses` made to
  read gov's own row instead of its argument, each case that cuts a row the real guard holds answers nothing and
  fails. The slashless case stays green under that break, which is the finding, and the cases beside it are what
  red. Observed by AC1.

## 3. Non-goals (OUT)

- Printing a line per required path. The bar's output keeps unit 48 S16's one coverage line.
- The list the match grades: `TOOL-dFurnishedOrders-54` (id 3). The glob rows: `TOOL-dFurnishedOrders-55`
  (id 18). The one-way rule: `TOOL-dFurnishedOrders-53` (id 11).
- The report's left-shift gate (a spec-lint on fixtures "passed as arguments"): no clause of this
  build names it.
- An answer in unit 52's ledger. Its AC6 was answered as written, with the guards passed as arguments.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-52` — AC6's slashless case, which S1 reads beside the case that takes the same row out, and S3's break (id 25)
- **consumes-from** `TOOL-dFurnishedOrders-54` — S1's answer over the guard argument, from which S1 settles that no map is returned (ids 3 and 25)
- **hands-off** `TOOL-dFurnishedOrders-59` — S1 as settled, the named misses in place of a returned dict, by which unit 59 S3 shows its planted row was graded (id 19 of the eighth audit)
- **hands-off** `TOOL-dFurnishedOrders-60` — S1 as settled, the named misses in place of a returned dict, which unit 60 S1 reads for the scratch-kit path (id 7 of the eighth audit)

## 4. Design

### What each landed case shows

| guard handed to `derive_guard_misses` | the answer, as landed | under the staged break |
|---|---|---|
| gov's row, as read | empty | empty |
| without the process-monitor home's row | `tools/process-monitor/` | empty, so the case fails |
| without the row of the flat source `check-wiring.sh` | `tools/check-wiring.sh` | empty, so the case fails |
| the home's row spelled as a glob | `tools/process-monitor/` | empty, so the case fails |
| the home's row with no trailing slash | empty | empty |

A probe over a scratch clone on 2026-12-23 read both columns, the break being a `derive_guard_misses` that takes
gov's row whatever it is handed. The older `[dBR-4 S10]` case, which cuts two inputs' rows, failed with them.

### What it does not check

- Which of several rows covers a path. No criterion of this build asks it.
- That a function reads its argument in one call and not in another. One function body serves every case.

### Inventory

None: no name, id, row or record is minted.

### Migration

None: no row and no code moves.

### Rollout

Live already at `27ef06cc6e`. The pass runs at order 30 and writes its own ledger and this spec alone, so it
shares no path with units 53 to 55 and can run beside them.

### Files touched (estimate)

- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-56-1-acceptance-ledger.md`

### Alternatives rejected

- **A canary row only the copy carries.** It proves the copy was read, but says nothing of the rows that decided.
- **A printed trace line per required path.** It floods every bar run for a fact only a criterion reads.
- **Grade the slashless case by its verdict alone.** Both guards give that verdict, which is the finding. S1 reads
  it beside the case that takes the row out.

## 5. Production-readiness checklist

- security — N/A — no code moves.
- perf / scale — none: nothing is added to a run.
- error / empty / loading states — an empty required set is the arm's DEAD PROBE, landed by unit 48.
- observability — a failing case prints the misses it got.
- risks — none: S2 keeps the verdict and the output.
- testing — AC1 and AC2 by probes over a scratch clone; no new suite arm.
- migration — none.
- user docs — none: no user-facing step changes.

## 6. Acceptance criteria

- **AC1** — When `python -B -c` imports the suite of a scratch clone of the pass tip and calls
  `derive_guard_misses` over the set of `derive_apply_inputs` and a copy of the `govkit selftest` guard whose
  `{prefix}/process-monitor/` row is spelled with no trailing slash, the answer is empty. Over the same copy without
  that row it is `tools/process-monitor/` alone. With the function in the clone made to read gov's own row instead
  of its argument, `check_selftest_guard_inputs` called alone prints `FAIL` for the `[dFO-48 AC6]` cases without a
  kit's home row and without a flat source's row.
  Red when: the arm grades a guard other than the copy and every case stays green. It observes S1 and S3, held at
  `27ef06cc6e`.
  fixture: a scratch clone under `%TEMP%`, run-gates' `regen.py` loaded before the arm.
- **AC2** — When `check_selftest_guard_inputs` is called alone over the clone as cloned, it returns `None` and prints
  no `FAIL` line, and `git diff --name-only` over the pass's own commit names no path outside `memory/`.
  Red when: the pass changes the arm's verdict or its output. It observes S2, held at `27ef06cc6e`.
  fixture: the AC1 clone.

## 7. Gates

`spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `memory hygiene`

No arm is added or moved. The close's `govkit selftest` leg re-runs the landed cases of §4.

## 8. Open questions

- **F1 — How does a criterion show the copy's rows were graded (S1)?** Options: (a) by the misses alone, two copies
  that differ by one row; (b) a map from each required path to its covering row, returned by the arm; (c) a canary
  row; (d) a trace line per path. (b) was the fix when the arm read a manifest of its own choosing. Now the guard is
  an argument, and (b) says nothing the pair in (a) does not, at the cost of a second return of one rule's answer.
  RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor, which meets the skeptic-judged fix of id 25
  ("reds when the arm reads gov's manifest instead") with no code. options: (a) > (b) > (c) > (d) · pick: (a) ·
  admitted-by: principle.p18. widens: none · relaxes: none
- **F2 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F3 — How does this unit meet the units it lands on?** Units 48, 50 and 52 are built. RESOLVED (agent,
  2026-10-27, delegated): each item is re-grounded on them and records what a landed unit already closed, rung 1,
  the brief's rule, as §2 does over `27ef06cc6e`. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-6 promotions, id 25
  (HIGH, item H1, shared with ids 3 and 18).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullets mirroring TOOL-dFurnishedOrders-59, TOOL-dFurnishedOrders-60, promoted from the spec audit of the round-7 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-23 · title, §1 to §8, §10 · re-grounded on unit 52 at `27ef06cc6e`: the guard is an argument, and two landed cases that differ by one row show what a returned map would have said, so S1 is settled with no code (F1); S2 and S3 read held, and a probe saw the cut cases fail under S3's break; the pass writes its ledger alone and the leg line shrinks to what a record trips; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-53-landed-guard.

## 10. Reuse audit

The seams read, at `27ef06cc6e`; the unit extends none:

- `derive_guard_misses` and the `[dFO-48 AC6]`, `[dFO-52 AC6]` and `[dBR-4 S10]` cases of
  `check_selftest_guard_inputs`, for S1 and S3.
- `tools/check-spec-tokens.py#derive_tripped_legs`, whose tuples carry a tripping guard, read and left: the arm does
  not load the checker (unit 52 §8 F5).

For a reader of the covering row no existing seam fits the runner's match, which answers yes or no, and none is
built. The recall probe of 2026-10-27 returned this report's H1, unit 52 S16 and AC6, and TOOL-aMendedFleet-87's
`--legs-for` spec. None disagrees with source.

Recall terms used: `python tools/memory-recall/query.py "how does a coverage arm decide a guard
covers a directory without the symmetric trip" --terms "guard coverage check_guard_trips one-way
directory descriptor row legs-for UNEVALUATED glob GLOB_MAGIC fixture manifest"`
