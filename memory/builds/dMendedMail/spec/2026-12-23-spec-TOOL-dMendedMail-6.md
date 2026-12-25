# TOOL-dMendedMail-6 — the termination pending list loses the seven rows its landed builds name, once units 12 to 15 bound what each row parks

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 5 · closes TOOL-dPlacedRequest-110 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-6-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-6-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-6-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-6-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-6-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-6-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-6-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-6-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-6-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-6-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-6-6-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-6-6-builder.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

`python tools/loop/termination.py check` exits 1 at `e0f261ed` on seven stale rows of
`tools/loop/termination-pending.txt`, so the `loop termination` leg is red after its self-test passes.
Each wait or cycle those rows park still holds at the base. TOOL-dMendedMail-12 to TOOL-dMendedMail-15
declare the four bounds. This unit, built after them, then deletes the seven rows, so the check reads
clean and no live wait or cycle loses its excuse.

## 2. Scope (IN)

- **S1** — Delete from `tools/loop/termination-pending.txt` the seven rows §4's table names, and nothing
  else in the file. No row is added or rewritten. Observed by AC1, AC2, AC3.
  **Readers:**
  by name: `tools/loop/termination.py`, whose `read_termination_pending` opens the list by its
  `PENDING` constant; `help/loop.md`, `tools/loop/README.md` and `tools/loop/loop.toml` describe the
  list in prose and name no row.
  by value: `tools/loop/termination.py#check_counted` and `tools/loop/termination.py#check_wait`
  excuse the cycles and waits the rows name, and `tools/loop/termination.py#check_stale_rows` grades
  them. `tools/loop/termination.py#run_termination_plant` builds its in-memory plants on the real list,
  so the `stage-self-loop` plant, which owes exactly one `counted` finding, misses if a row leaves
  while its cycle still holds.

## 3. Non-goals (OUT)

- Declaring any bound in `tools/loop/loop.toml`, or the `limit` rule TOOL-dMendedMail-15 adds to
  `tools/loop/termination.py`. Units 12 to 15 own those edits.
- Changing `check_stale_rows`: its rule order, or the remedy text `delete the row` it prints on a landed
  row whose cycle still holds (§4 "What the check does not catch").
- Re-owning a row to another build, or adding one. The list is shrink-only.
- The eight rows whose builds have not landed: one `dScopedBuild` row, six `dIndexedDesign` rows and
  one `dRankedPlan` row, PINNED at `e0f261ed` on 2026-12-23. The check reads none of them stale.
- The brief's non-goals: the other held reds of run 51049694464, the `{prefix}` locator defect, and the
  slug grammar.

### Edges

- **consumes-from** `TOOL-dMendedMail-12` — the `deadline` and `on-deadline` on `item.build.ratify`,
  which free the row `wait · item.build.ratify · run.owner-deadline · dWellOiledMachine`; without them
  its deletion prints two `wait` findings on the item
- **consumes-from** `TOOL-dMendedMail-13` — B19's `from` written out without `paused`, which frees the
  row `cycle · paused -> paused · dWellOiledMachine`; without it its deletion prints a `counted` finding
- **consumes-from** `TOOL-dMendedMail-14` — the `at-bound` route of `item.review.fold` ending the
  program, which frees the row `cycle · item.review.dispose -> item.review.fold -> item.review.dispose ·
  dDeclaredLoop`; without it its deletion prints a `counted` finding
- **consumes-from** `TOOL-dMendedMail-15` — the `limits` marks, the `contended` wait and the `limit`
  rule, which free the four `dWitnessedBar` test-cycle rows; without them their deletion prints a
  `counted` finding per cycle

## 4. Design

### How the check reads a row stale

`tools/loop/termination.py#check_stale_rows` grades each pending row over gov's own definition in
four branches, first match wins. A row whose build is in `gov["landed"]` is stale. Otherwise, a `wait`
row whose item gov lacks, or whose item declares `deadline`, is stale. Otherwise, a `cycle` row whose
cycle `tools/loop/termination.py#derive_counted_graphs` over gov no longer yields is stale. The landed
set is `tools/policy/check_policy.py#derive_landed_owners`, which is
`tools/policy/check_policy.py#derive_landed_builds` over the catalogue owners. A build lands there by
half (1), every spec terminal, or by half (2), a run record whose base a first-parent merge touching
its `RUN.md` carries.

The landed branch comes first, so a landed row is reported stale whether or not its wait or cycle
still holds. Whether a row's wait or cycle is resolved is therefore read from the same module's other
derivations: `derive_counted_graphs` and `tools/loop/loop_lib.py#scan_cycles` over gov for each cycle
row, and gov's item row for the wait row. Both were read through
`tools/loop/termination.py#read_termination_inputs` at the base. The whole composition was then
checked by `tools/loop/termination.py#check_termination` with the seven rows removed from its pending
list.

### The seven rows and the unit that frees each

The base figures are PINNED: measured on 2026-12-23 at `e0f261ed` by
`python tools/loop/termination.py check` and by the derivations named above.

| Row | Build | README status | Landed by | Held at the base | Freed by |
|---|---|---|---|---|---|
| `wait · item.build.ratify · run.owner-deadline` | dWellOiledMachine | CLOSED | half (1) | yes: the item declares no `deadline` | TOOL-dMendedMail-12 |
| `cycle · paused -> paused` | dWellOiledMachine | CLOSED | half (1) | yes | TOOL-dMendedMail-13 |
| `cycle · item.review.dispose -> item.review.fold -> item.review.dispose` | dDeclaredLoop | DEFERRED | half (2) | yes | TOOL-dMendedMail-14 |
| `cycle · item.test.flakes -> item.test.select -> item.test.verdict -> item.test.route -> item.test.flakes` | dWitnessedBar | DEFERRED | half (2) | yes | TOOL-dMendedMail-15 |
| `cycle · item.test.flakes -> item.test.verdict -> item.test.route -> item.test.flakes` | dWitnessedBar | DEFERRED | half (2) | yes | TOOL-dMendedMail-15 |
| `cycle · item.test.merge -> item.test.select -> item.test.verdict -> item.test.merge` | dWitnessedBar | DEFERRED | half (2) | yes | TOOL-dMendedMail-15 |
| `cycle · item.test.route -> item.test.verdict -> item.test.route` | dWitnessedBar | DEFERRED | half (2) | yes | TOOL-dMendedMail-15 |

The README statuses are each build's `**Build status:**` line: `memory/builds/dWellOiledMachine/README.md`,
`memory/builds/dDeclaredLoop/README.md` and `memory/builds/dWitnessedBar/README.md`. dDeclaredLoop and
dWitnessedBar each hold one DEFERRED spec, `TOOL-dDeclaredLoop-34` and `TOOL-dWitnessedBar-28`, so half
(1) leaves them out and half (2) reads them landed. Neither deferred spec bounds a row above.

At the base, all seven removed, `check_termination` returns eight findings: six `counted` findings, one
per cycle row, and two `wait` findings on `item.build.ratify`. Each sibling's spec hands its rows'
deletion to this unit. What each declares, read in its spec as it stands:

- TOOL-dMendedMail-12 gives `item.build.ratify` `deadline = "policy.run.owner-deadline"`, a third
  outcome `parked` routed to `stand-in:{prefix}/runtime/owner_items.py`, and `on-deadline = "parked"`.
  The second branch of `check_stale_rows` then reads the row stale on its own, and `check_wait` passes
  the item without it.
- TOOL-dMendedMail-13 writes B19's `from` as every open state but `paused`, so the build table holds no
  cycle.
- TOOL-dMendedMail-14 routes `item.review.fold`'s `at-bound` to `stand-in:{prefix}/unattended/unattended.sh`,
  the target `released` names, so the review cycle is gone.
- TOOL-dMendedMail-15 marks `item.test.verdict` and `item.test.flakes` with `limits` and `on-limit`,
  turns `item.test.route`'s `contended` into a wait on itself under `policy.flow.wait-ceiling`, and adds
  the rule `limit` to `tools/loop/termination.py`. `derive_counted_graphs` then sets a limited route
  aside only where its limit passed that rule. The four test cycles are gone, and over gov the fourth
  branch reads each row stale on its own.

So after the four land, every one of the seven rows is stale by two branches, and none is load-bearing.
The deletion is the whole of this unit's diff. A builder who finds one of the four unlanded stops: the
row it frees is not deleted, and the unit is not done.

### What the check does not catch

A row whose build is open but whose cycle was fixed is caught: the fourth branch reads a cycle row stale
whatever its build. A planted `cycle · item.design.ready -> item.design.ready · dIndexedDesign` row,
dIndexedDesign unlanded, printed `stale: gov's counted graph no longer holds the cycle; delete the row`
at the base. What it does not catch:

- A landed row whose wait or cycle still holds. The landed branch short-circuits the other three, so
  the finding reads `delete the row` for a row whose deletion reds `counted` or `wait`. All seven rows
  were that case at the base. AC3 is the guard this unit leaves: it observes that the deleted rows were
  owed only while their bounds were absent.
- A cycle or wait held in the composition and not in gov. Staleness reads gov alone, so a cycle only a
  repository overlay's items close is no stale finding. A deletion then reds as `counted` over the
  composition instead.
- Any staleness under `check --build` or at the step boundary. Those read the list only to excuse.

### Files touched (estimate)

- `tools/loop/termination-pending.txt`

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/termination.py check` runs at the unit's tip, with the deletion and
  units 12 to 15 committed, it exits 0, prints `loop: termination · gov · 0 finding(s)` and no `stale:`
  line, and its pending line reads `0 wait row(s) · 8 cycle row(s)`. TOOL-dMendedMail-15's `limit` rule
  is among the rules run, so its zero counts here too.
  Red when: a row is deleted before the unit that frees it lands, so a `counted` or `wait` finding names
  it; a sibling's mark fails the `limit` rule; or a landed row is left, so a `stale:` line names it.
  figure: the zero is DERIVED at observation; `0 wait row(s) · 8 cycle row(s)` is PINNED, the base's
  1 and 14 less this unit's seven rows, measured on 2026-12-23 at `e0f261ed`.
  fixture: the composed items are read at HEAD, so an uncommitted edit is not what the check grades.
- **AC2** — When `git diff --numstat e0f261ed -- tools/loop/termination-pending.txt` runs at the unit's
  tip, it prints `0` added and `7` deleted lines for the file, and the deleted lines are the seven rows
  of §4's table.
  Red when: a row is rewritten, re-owned or added, or a row outside §4's table is deleted.
  figure: `7` is PINNED at `e0f261ed` on 2026-12-23; units 12 to 15 leave the file unedited.
- **AC3** — When `python -c "import sys; sys.path.insert(0,'tools/loop'); import termination as t; c=t.read_termination_inputs('.'); c['pending']=[p for p in c['pending'] if p['build'] not in c['gov']['landed']]; i={r['tag']:r for r in c['items']}; i['item.build.ratify'].pop('deadline',None); [r.update({'from':['@open']}) for r in c['rows'] if (r.get('item'),r.get('outcome'))==('item.life.request','pause')]; i['item.review.fold']['routes']['at-bound']='item.review.dispose'; i['item.test.flakes'].pop('limits',None); f=[x[:2] for x in t.check_termination(c)]; print([any(s in x[1] for x in f if x[0]==r) for r,s in (('wait','item.build.ratify'),('counted','paused -> paused'),('counted','item.review.dispose -> item.review.fold'),('counted','item.test.flakes'))])"`
  runs from the repository root at the unit's tip, it prints `[True, True, True, True]`. It undoes, in
  memory, one bound of each of units 12 to 15, with no pending row excusing it, and each undone bound
  turns the check red on the wait or cycle its deleted row parked.
  Red when: the check excuses an unbounded wait or cycle with no pending row, so a row deleted without
  its bound would pass; or a sibling's bound is held by something the probe does not undo.
  figure: read `[True, True, True, True]` at `e0f261ed` on 2026-12-23, PINNED, where the bounds are
  absent and the probe drops the seven rows.
  The run takes about 8 s, PINNED, read on node d on 2026-12-23.

## 6. Gates

`loop termination`

The leg is held: it runs only on the owner's typed `slow suites:` line, else it is named OWED (the
brief's gates). AC1 observes the same check directly. No arm is added or moved.

## 7. Open questions

- **F1 — How does the row `wait · item.build.ratify · run.owner-deadline · dWellOiledMachine` leave the
  list?** Its key landed and its item declared no deadline at the base.
  - (a) TOOL-dMendedMail-12 declares `deadline = "policy.run.owner-deadline"` on `item.build.ratify`,
    with a third outcome `parked` as its `on-deadline`; this unit then deletes the row.
  - (b) Re-own the row to an open build that will declare the deadline. AC2 then reads one rewritten
    row, and no open build is named to own it.
  - (c) Delete the row now. The check prints two `wait` findings on the item and exits 1.
  - Recommendation (a): the key exists and the house pattern is written; it fixes the wait at its cause.
  RESOLVED (agent, 2026-12-23, delegated): (a), by the driver on the owner's answer "Go on, decide unit
  6" under the brief's Owner confirmation, built by TOOL-dMendedMail-12.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F2 — How does the row `cycle · paused -> paused · dWellOiledMachine` leave the list?** B19 from
  `@open` re-entered `paused` from `paused` at the base.
  - (a) TOOL-dMendedMail-13 writes B19's `from` out without `paused`, as E1 to E5 write their states
    out; this unit then deletes the row.
  - (b) Re-own the row to an open build. Same cost as F1 (b).
  - (c) Delete the row now. The check prints a `counted` finding on the build table and exits 1.
  - Recommendation (a).
  RESOLVED (agent, 2026-12-23, delegated): (a), by the same answer, built by TOOL-dMendedMail-13.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — How does the row `cycle · item.review.dispose -> item.review.fold -> item.review.dispose ·
  dDeclaredLoop` leave the list?** No draw site recorded `item.review.fold`'s `at-bound` route.
  - (a) TOOL-dMendedMail-14 routes `at-bound` to the program's end, where the driver already stops a
    subject's review; this unit then deletes the row, and TOOL-dLandedOwners-5 is advanced with it.
  - (b) Re-own the row to the open build that will bound it, the second option TOOL-dLandedOwners-5
    accepts. AC2 then reads one rewritten row.
  - (c) Delete the row now. The check prints a `counted` finding and exits 1.
  - Recommendation (a): it bounds the cycle at its cause, as the brief's goal asks.
  RESOLVED (agent, 2026-12-23, delegated): (a), by the same answer, built by TOOL-dMendedMail-14.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F4 — How do the four dWitnessedBar test-cycle rows leave the list?** Their re-entries are
  contention, which `tools/loop/budget.py#CONTENTION` draws nothing for.
  - (a) TOOL-dMendedMail-15 names the limit code enforces on each repetition, with the graded `limits`
    mark and its `limit` rule; this unit then deletes the four rows.
  - (b) Re-own the rows to the open build that will bound them. AC2 then reads rewritten rows.
  - (c) Delete the rows now. The check prints four `counted` findings and exits 1.
  - Recommendation (a), one unit for the four, since one rule bounds them all.
  RESOLVED (agent, 2026-12-23, delegated): (a), by the same answer, built by TOOL-dMendedMail-15.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §1 §2 §3 §4 §5 §7 · S1 · AC1 AC2 AC3 · F1 to F4 resolved to (a) on the
  owner's "Go on, decide unit 6"; order 5 after units 12 to 15, a consumes-from edge to each in place
  of the external one; the title, scope, design and criteria state the deletion of the seven rows;
  AC1 holds with TOOL-dMendedMail-15's `limit` rule; AC3 added, a deleted row without its bound reds.
- rev-3 · 2026-12-23 · §5 · AC3's run time carries its pin on its own line. Each claim about what units
  12 to 15 declare was checked against the merged code at `697c710e45`, and none needed correcting.
