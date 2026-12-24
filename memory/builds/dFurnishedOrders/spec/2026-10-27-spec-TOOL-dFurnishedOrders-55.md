# TOOL-dFurnishedOrders-55 — a glob row of the `govkit selftest` guard is printed as unevaluated and is never a verdict: the two landed cases that count glob rows start from the guard without its own

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base 5647189e · streams tooling · order 30 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-55-deviation-551.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-55-deviation-551.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-55-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-55-1-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-55-deviation-931.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-55-deviation-931.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-53-landed-guard.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-53-landed-guard.md) | research | TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-59 |
| [2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-6 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-50-spec-audit-round1.md`)
confirmed finding **id 18 at HIGH**, report item **H1**. Item H1 merges ids 3, 18 and 25. Each takes
its own unit: id 3 is `TOOL-dFurnishedOrders-54` and id 25 is `TOOL-dFurnishedOrders-56`.

As audited, `TOOL-dFurnishedOrders-52` S16 promised an unevaluated line for a glob guard row, and the reader it
named, `tools/policy/check_policy.py#read_legs_for`, drops those lines. Unit 52 landed another source.
`derive_glob_rows(guard)` of `tools/govkit/selftest.py` answers the rows `glob.has_magic` of the standard library
names (its §8 F6), and `check_selftest_guard_inputs` prints each one.

One half of the promise is still open at `27ef06cc6e`. Unit 52's two `[dFO-52 AC6]` cases compare every glob row
of an edited guard with the one row each case planted. A glob row in gov's own guard joins both answers, so both
cases fail, and a row the arm calls unevaluated turns the leg red. No row of the guard is a glob today. This unit
makes the two cases start from the guard without its own glob rows.

## 2. Scope (IN)

Each item is read against `27ef06cc6e`, where unit 52 is landed. "Held" means the item stands there, so the
pass owes its observation alone. "Left" is what the pass builds. One changed line is left, in S2.

- **S1** — The glob rows come from the guard the match grades. Held; the pass owes its observation alone.
  `check_selftest_guard_inputs` hands one list to `derive_guard_misses` and to `derive_glob_rows`, and the glob
  test is the standard library's, so the suite types no pattern. Observed by AC2.
- **S2** — Printed, and never a verdict. Held: after its coverage line the arm prints
  `guard coverage: unevaluated <row>` for each glob row, spelled as the manifest spells it, and the runner's
  literal match lets such a row cover nothing, so a path only it would cover is a miss.
  Left: the loop behind the two `[dFO-52 AC6]` cases builds its rows from the guard as read. The pass has it leave
  out the rows `derive_glob_rows(guard)` answers, so each case reads the one row it respells, whatever gov's guard
  holds. Observed by AC1 and AC2.
- **S3** — The coverage line keeps its two counts. Settled with no code (§8 F4). Each glob row has its own line
  right under the coverage line, so a third count would repeat what those lines show, and `[dFO-52 AC6]` reds when
  a planted glob row is not answered. The pass owes the observation of the lines alone. Observed by AC1.

## 3. Non-goals (OUT)

- Evaluating a glob row. The runner's match is literal, and `derive_glob_rows` states that what the glob would
  match is unchecked.
- The list the match grades: `TOOL-dFurnishedOrders-54` (id 3). The one-way rule: `TOOL-dFurnishedOrders-53`
  (id 11). What shows the list was read: `TOOL-dFurnishedOrders-56` (id 25).
- Adding a glob row to `tools/gate-legs.json`. AC1 adds one in a scratch clone alone.
- Changing `read_legs_for`. `policy fixtures` reads it, and its drop is right for that caller.
- The report's left-shift gate (a spec-lint on fixtures "passed as arguments"): no clause of this
  build names it.
- An answer in unit 52's ledger. Its AC6 holds over the guard as landed and was answered as written.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-52` — S16's unevaluated glob row and AC6's glob case, whose rows S2 frees from the glob rows of gov's own guard (id 18)
- **consumes-from** `TOOL-dFurnishedOrders-54` — the guard argument S1 of unit 54 reads as the list graded, whose glob rows S1 reads (ids 3 and 18)

## 4. Design

### The two cases, after this unit

```
row   := the process-monitor home's row, as the manifest spells it
for (spelled, misses, globs) in the glob case, the slashless case:          as landed
    rows := [spelled if g == row else g  for g in guard
             if g not in derive_glob_rows(guard)]                           S2, the changed line
    require row in guard and (derive_guard_misses(required, rows), derive_glob_rows(rows)) == (misses, globs)
```

A glob row covers nothing under the literal match, so leaving it out moves no miss.

| state of gov's guard | the two cases at `27ef06cc6e` | after this unit |
|---|---|---|
| no glob row, as landed | pass | pass |
| a glob row beside the home row | both fail | pass, and the row is printed |

A probe over a scratch clone on 2026-12-23 read the middle column, the second row with
`{prefix}/process-monitor/*.py` added to the clone's manifest.

### What it does not check

- What a glob row would cover. The arm says it did not evaluate the row, and stops there.
- Glob rows of other legs. Only the `govkit selftest` row is read.

### Inventory

None: no function, flag, file or printed form is minted.

### Migration

None: no reading of the arm is retained.

### Rollout

Live at landing, at order 30. Of units 53 to 56 this one alone writes `tools/govkit/selftest.py`, so it can run
beside the other three. `TOOL-dFurnishedOrders-59` edits the same function one step later. The lander mints
govkit's version, so the pass moves none.

### Files touched (estimate)

- `tools/govkit/selftest.py`
- `memory/map/generated/symbols.json` (regenerated by `python tools/codebase-map/gen_map.py --write`
  when the staged `.py` edit moves it)

The pass also writes its own ledger.

### Alternatives rejected

- **A third count on the coverage line.** It is derived from the lines under it (S3).
- **Load the checker for its own glob pattern.** Unit 52 §8 F6 keeps that file out of the suite's inputs.
- **Treat a glob row as covering what it would match.** That is a second evaluator beside the runner's match.

## 5. Production-readiness checklist

- security — N/A — a self-test case's rows; no surface moves.
- perf / scale — one more pass over the guard's rows, in memory.
- error / empty / loading states — a guard with no glob row prints no unevaluated line.
- observability — each glob row is named on a line of its own.
- risks — a path covered by a glob row alone is still a miss, which is S2's rule and reds the arm by name.
- testing — AC1 and AC2 by probes over a scratch clone; the arm of §7 at the close.
- migration — none.
- user docs — none: a self-test arm.

## 6. Acceptance criteria

- **AC1** — When `check_selftest_guard_inputs` is called alone, outside its suite and with run-gates' `regen.py`
  loaded first, over a scratch clone whose `govkit selftest` guard gains `{prefix}/process-monitor/*.py` beside the
  home row, it prints `guard coverage: unevaluated {prefix}/process-monitor/*.py` after its coverage line and no
  `FAIL` line. Over the clone as cloned it prints no unevaluated line and no `FAIL` line.
  Red when: a glob row of the guard goes unprinted or fails a check, as it fails both `[dFO-52 AC6]` cases at
  `27ef06cc6e`.
  fixture: a scratch clone under `%TEMP%`, the row added to its `tools/gate-legs.json`.
- **AC2** — When `python -B -c` calls `derive_guard_misses` over the set of `derive_apply_inputs` and a copy of the
  guard whose `{prefix}/process-monitor/` row is replaced by `{prefix}/process-monitor/*.py`, the answer is
  `tools/process-monitor/` alone, and `derive_glob_rows` over the same copy answers that row alone.
  Red when: a path covered only by a glob row reads as covered, or the glob rows are read from another list. It
  observes S1 and the held half of S2, held at `27ef06cc6e`.
  fixture: a copy of the guard in memory.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `policy fixtures` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map coverage + freshness` · `codebase-map adopter e2e` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/govkit/selftest.py · covers AC1 AC2 · no new check: the two `[dFO-52 AC6]` cases of `check_selftest_guard_inputs` build their rows from the guard without its own glob rows, staged by adding `{prefix}/process-monitor/*.py` to a scratch clone's guard and running the arm as landed, after deleting `tools/govkit/__pycache__` and running Python with `-B` · none

## 8. Open questions

- **F1 — Where do the arm's glob rows come from?** Options: (a) the guard list the match grades, tested by
  `glob.has_magic`, as unit 52 landed it; (b) the same list, tested by the checker's `GLOB_MAGIC`; (c) the
  checker's `UNEVALUATED` lines. (b) makes the checker an input of the suite. (c) names the real manifest's rows,
  never an edited copy's. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor, which yields to unit
  52 §8 F6. options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F2 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F3 — How does this unit meet the units it lands on?** Units 48, 50 and 52 are built. RESOLVED (agent,
  2026-10-27, delegated): each item is re-grounded on them and records what a landed unit already closed, rung 1,
  the brief's rule, as §2 does over `27ef06cc6e`. widens: none · relaxes: none
- **F4 — Does the coverage line count the glob rows (S3)?** Options: (a) no, the lines under it name them; (b) a
  third field, `<u> unevaluated`. (b) prints a zero on every run today and a number the reader can already see on
  any other. No code of the tree parses the line. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F5 — What frees the two landed cases from gov's own glob rows (S2)?** Options: (a) build their rows from the
  guard without its glob rows; (b) add the guard's glob rows to what each case expects; (c) leave them. (c) keeps
  a red for a row the arm says is no verdict. (b) has to rebuild the answer's order. RESOLVED (agent, 2026-12-23,
  delegated): (a), rung 3, the one that meets S2 in one line. options: (a) > (b) > (c) · pick: (a) · admitted-by:
  principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-6 promotions, id 18
  (HIGH, item H1, shared with ids 3 and 25).
- rev-2 · 2026-12-23 · title, §1 to §8, §10 · re-grounded on unit 52 at `27ef06cc6e`: `derive_glob_rows` reads the guard it is handed and the arm prints each row, so S1 and the printing half of S2 read held; S2 owes the one line that keeps a glob row of gov's guard from failing the two `[dFO-52 AC6]` cases, which a probe saw; S3's third count is not built (F4); AC1 reads the arm over a clone with a glob row, and the printed row keeps its `{prefix}`; a pass moves no version line, so the kit-epoch leg leaves the leg line; F4 and F5 are new; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-53-landed-guard.

## 10. Reuse audit

The seams, read at `27ef06cc6e`:

- `derive_glob_rows` of `tools/govkit/selftest.py`, reused as it stands by the line S2 changes, and
  `check_selftest_guard_inputs`, whose loop that line is in.
- `tools/check-spec-tokens.py#GLOB_MAGIC` and `tools/policy/check_policy.py#read_legs_for`, read and left, for F1.

For a second reader of glob rows no existing seam fits better than `derive_glob_rows`, and none is built. The
recall probe of 2026-10-27 returned this report's H1, unit 52 S16, and TOOL-aMendedFleet-87's `--legs-for` spec,
whose rule that a glob guard is unevaluated this unit keeps.

Recall terms used: `python tools/memory-recall/query.py "how does a coverage arm decide a guard
covers a directory without the symmetric trip" --terms "guard coverage check_guard_trips one-way
directory descriptor row legs-for UNEVALUATED glob GLOB_MAGIC fixture manifest"`
