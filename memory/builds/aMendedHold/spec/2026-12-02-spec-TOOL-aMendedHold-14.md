# TOOL-aMendedHold-14 — the stale-build plant re-points one outcome of the research item and keeps the rest of its routes

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 10

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `loop termination` fails one of its sixteen plants, `stale-build`, because the plant
replaces the whole route table of `item.plan.research` with one route and the item now declares a
second outcome. The plant re-points the one outcome it means to move and keeps the others, so it is
built again and holds. The leg's exit stays 1 on a second cause this unit does not own, which
section 4 states with its evidence.

## 2. Scope (IN)

- **S1** — `tools/loop/termination.py#run_termination_plant` builds the `stale-build` plant by
  setting the `answered` route of `item.plan.research` to `item.plan.place` over the item's own
  route table. Observed by AC1.
- **S2** — Nothing else of the suite moves: no other plant, no row of `PLANTS`, and no clause of
  `termination.py#check_plant_found`. Observed by AC2.
- **S3** — The leg's plant summary reads sixteen cases and none failed. Observed by AC3.

## 3. Non-goals (OUT)

- **The five stale pending rows are not closed by this unit.** `python tools/loop/termination.py
  check` exits 1 over gov's own composition, apart from every plant, so the leg stays red after this
  fix. Section 4 holds the reading and the standing owner decision on it. The build's rule is one
  cause to one unit, and this cause's fix is a design choice inside the loop definition.
- No edit to `tools/loop/loop.toml` or `tools/loop/termination-pending.txt`.
- No change to `tools/loop/loop_lib.py`, whose program check refuses an outcome with no route. It is
  the grader that reads red, and it is right.
- No change to what the plant asserts: `check_plant_found` keeps owing no finding that names a stale
  row.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

`python tools/loop/termination.py --fixture --plant stale-build` was run alone on 2026-12-02. It
exits 2 and prints `UNARMED · the plant could not be built`, naming `the item item.plan.research
outcome probe has no route`. The suite owes the plant exit 0, so the case fails.

The plant copies the definition's item rows and then assigns `item.plan.research` a route table of
one entry, `answered` to `item.plan.place` (`tools/loop/termination.py@c8525e2cf135:585`). The item
declares two outcomes, `answered` and `probe` (`tools/loop/loop.toml@30a870192599:1464`), and routes
both (`tools/loop/loop.toml@30a870192599:1467`). The one-entry table drops the `probe` route. The
program check then refuses the composition
(`tools/loop/loop_lib.py@c52c0f462ee1:1578`), before any termination rule runs.

The `probe` outcome arrived with commit 09732d80b, TOOL-dPlacedRequest-7, the probe program. In
that commit's parent the item declares `answered` alone, so the plant's one-entry table was whole
when commit b6c23d4fd, TOOL-dDeclaredLoop-33, wrote it. The record
`memory/builds/dQuietDisk/build/2026-11-23-build-TOOL-dQuietDisk-1-leg-tail-38.md` holds the same
refusal line from 2026-11-23.

### Product or suite

The defect is in the suite. The plant states its intent in `PLANTS`: a pending cycle row over a
build's composition whose own rows break the cycle. Breaking the cycle between `item.plan.record`
and `item.plan.research` needs the `answered` route moved and nothing else. Dropping the item's
other route was a side effect of how the plant wrote the move, harmless while the item had one
outcome. The definition gained the outcome through a landed unit, and the check that refuses the
plant is the product working.

### The fix

One line changes. The plant keeps the item's own routes and sets one of them:

```python
research["routes"] = dict(research["routes"], answered="item.plan.place")
```

The fix was probed on 2026-12-02 from a scratch script that compiled `termination.py` with that one
line replaced, with no edit to the tree. The plant then prints `tPlant@0123abcd · 0 finding(s)` and
`loop: fixture · stale-build · held`, and exits 0. PINNED, measured 2026-12-02 on node `a`.

The plant asserts as much as it did. Its clause of `check_plant_found` is unchanged, and the cycle
it breaks is the one the pending list's `dRankedPlan` row names. The kept `probe` route leads to a
stand-in and re-enters no item, so it restores no cycle: the probe read zero findings.

No help page moves. `help/loop.md` names no plant of this suite.

### The second cause, which this unit leaves

`python tools/loop/termination.py check` was run on 2026-12-02 and exits 1 with `gov · 5
finding(s)`. Each finding names a `cycle` row of `tools/loop/termination-pending.txt` as stale
because its build has landed. `termination.py#run_selftest` returns that exit ahead of the plants'
(`tools/loop/termination.py@c8525e2cf135:654`), so the leg is red with every plant held.

| Pending row's build | Rows | Ask on file |
|---|---|---|
| `dDeclaredLoop` | 1 | `TOOL-dLandedOwners-5`, open |
| `dWitnessedBar` | 4 | none found by a search of every build's `BACKLOG.md` on 2026-12-02 |

The finding's own remedy, deleting the row, does not close it. A read-only probe on 2026-12-02
dropped the five rows from gov's composition in memory. All five cycles still hold in gov's counted
graph, and the check then read five `counted` findings in place of the five stale ones.

The owner ruled on the first row on 2026-11-19, as fork F1 option (a) of build `dLandedOwners`: the
held leg reads red until a later build bounds the cycle in the loop definition or re-owns the row.
That ruling is recorded in `memory/builds/dLandedOwners/BACKLOG.md`. So this cause is a row of this
build's owner-decision record, with the table above as its evidence, and not a fix of this unit.

### Alternatives rejected

- Deleting `probe` from the planted item's outcomes as well. The plant would then diverge from the
  live item in two fields where one is needed.
- Routing the plant around the program check. That is the grader edited so its own red goes away.
- Deleting or re-owning the five pending rows inside this unit. It is a second cause, and the probe
  above shows deletion alone trades five findings for five others.

### Files touched (estimate)

- `tools/loop/termination.py`

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/termination.py --fixture --plant stale-build` runs, it exits 0
  and prints `loop: fixture · stale-build · held` after a line reading `tPlant@0123abcd · 0
  finding(s)`.
  Red when: the plant assigns a route table that lacks an outcome the item declares, where it exits
  2 and prints `UNARMED`, the base reading.
  - `cost:` under two minutes; the plant composes the live definition in memory.
- **AC2** — When `git diff --numstat 41554698f -- tools/loop/termination.py` runs, it prints `1`,
  `1` and the path.
  Red when: the diff touches `check_plant_found`, another plant, or a termination rule.
  - `figure:` PINNED. The one line is `tools/loop/termination.py@c8525e2cf135:585`, read
    2026-12-02.
- **AC3** — When the leg `loop termination` runs alone at the fix commit, its plant summary line
  reads `selftest · PASS · 16 case(s) · 0 failed`, where the base run's read `1 failed:
  stale-build`.
  Red when: any case line reads `FAIL`.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `fixture:` the leg's exit stays 1 while `gov · 5 finding(s)` stands, so this criterion reads the
    summary line and not the exit.
  - `figure:` DERIVED. 16 is the length of `PLANTS`, and both summary lines are read from the two
    runs' own logs.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It owes sixteen held cases at the fix commit against fifteen at the base.
Its exit is 1 at both, on the second cause section 4 states, and that reading goes to the
owner-decision record. Both readings land under `build/`. The unit adds and moves no arm: the plant
`stale-build` is red at the base and is the regression arm.

`loop termination`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

The seam is `tools/loop/termination.py#run_termination_plant` itself, which already copies the
definition's item rows through `termination.py#read_plant_base` and edits one row per plant; the
unit changes how one plant edits its row and builds nothing.
`tools/codebase-map/reuse_lookup.py "a termination plant re-points one route of a live item row"`
ranked `read_item_rows` of `tools/loop/loop_lib.py`, the reader the plant's base already uses.
Recall returned the TOOL-dPlacedRequest-7 reuse scout for the `probe` outcome, the `dQuietDisk` leg
tail as the earlier sighting, and the ask `TOOL-dLandedOwners-5` for the second cause.

Recall terms used: slug grammar BUILD_SLUG_RE write_record fixture plant tFix guard termination
stale-build probe outcome route pending cycle
