# TOOL-aMendedHold-5 — the loop definition pins no version for the flake record kind its own item returns

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 4

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

`python tools/loop/loop_items.py check` refuses gov's own loop definition, because
`item.test.flakes` returns `record-kind.flake` and no `[[record-version]]` row pins that kind. The
legs `loop item kind` and `loop splice check` both owe that check an exit 0, over the live tree and
over a scratch copy of it. The definition gains the missing row, so both legs are green alone.

## 2. Scope (IN)

- **S1** — `tools/loop/loop.toml` carries one more `[[record-version]]` row, for
  `record-kind.flake` at version 1 with the hash of its row in the record table. Observed by AC1.
- **S2** — Nothing else moves: no other row of the definition, and no suite or checker under the
  loop kit. Observed by AC2.

## 3. Non-goals (OUT)

- **The leg `loop termination` is not closed by this unit, because its cause is a different one.**
  The roster groups it here on its reading. Its one failing case, `stale-build`, exits 2 because
  the plant replaces the whole `routes` table of `item.plan.research` with one `answered` route
  (`tools/loop/termination.py@c8525e2cf135:585`), while that item now also declares the outcome
  `probe` (`tools/loop/loop.toml@30a870192599:1464`). The program check then refuses the plant
  with `the item item.plan.research outcome probe has no route`, read on 2026-12-02 from
  `python tools/loop/termination.py --fixture --plant stale-build`. That defect is in the suite's
  plant, not in the definition, and it holds with or without the row S1 adds. The build's rule is
  one cause to one unit, so it owes a unit of its own on the roster. The fix probed for that unit
  re-points the one outcome and keeps the others, `dict(research["routes"],
  answered="item.plan.place")`, and the plant then reads zero findings and no miss.
- No change to `tools/loop/loop_items.py#check_record_versions`. It is the grader that reads red,
  and it is right: a typed kind an item returns is pinned or refused.
- No change to the `flake` row of `KINDS` in `tools/memory-tree/build_records.py`, and no change to
  what `item.test.flakes` returns.
- No kit version bump in this unit. `tools/govkit/govkit.py#cmd_epoch` reports a moved kit as owed
  at the lander, and this build lands nothing.
- A case of either leg that reads red once the row is in is a new reading. It is recorded and
  parked, and it is not fixed inside this unit.

## 4. Design

**The cause, and where it sits: the product.** `check_record_versions` refuses every item whose
`returns` names a key of the record table's `KINDS` that no `[[record-version]]` row pins
(`tools/loop/loop_items.py@20c70eb78057:347`). `item.test.flakes` has returned `record-kind.flake`
since commit `4785b5c94` (`tools/loop/loop.toml@30a870192599:1946`), when `flake` was no typed
kind and the check passed it by. Commit `dd90f8abb` typed the kind by adding `flake` to `KINDS`
(`tools/memory-tree/build_records.py@588abac68a35:280`) and touched nothing under the loop kit, so
the definition kept six pinned kinds and gained none (`tools/loop/loop.toml@30a870192599:1157`).
The definition is shipped data, and it has been refused by its own check since that commit. The
record `memory/builds/dQuietDisk/build/2026-11-23-build-TOOL-dQuietDisk-1-leg-tail-34.md` holds the
same refusal line from 2026-11-23.

**How one refusal reds two legs.** Both were read on 2026-12-02.

| Leg | Where the refusal lands |
|---|---|
| `loop item kind` | Its `check` case runs `run_check` over this tree and owes exit 0; the check exits 1. Every plant owing exit 0 runs the same check in a scratch copy of the kit, which carries the same definition. |
| `loop splice check` | Its `factory` case runs the item kind's check in a scratch and owes exit 0 (`tools/loop/splice.py@119677da4bae:481`); the base log reads `item check exited 1, owed 0`. |

The base reading of `loop item kind` is a kill at its ceiling under a loaded node, not a reading of
its cases. Build `aDietedBar` read the same leg `fail` in 187.4 s alone, in
`memory/builds/aDietedBar/build/2026-12-02-build-TOOL-aDietedBar-1-alone.tsv`. The cause above was
read directly instead: the live check exits 1 on the one refusal line, and so does the check inside
a tree built by `tools/loop/loop_items.py#build_scratch_tree`.

**The fix.** One row follows the `record-kind.probe` row, the last of the table, in the file's own
line ending:

```toml
[[record-version]]
kind = "record-kind.flake"
version = 1
fields = "414adfe6"
```

`414adfe6` is `tools/loop/loop_items.py#derive_record_hash` over `KINDS["flake"]`. The precedent is
`TOOL-dPlacedRequest-7`, which added the `probe` and `probe-trigger` rows beside the items that
return them. The fix was probed on 2026-12-02: a scratch tree with this row committed answers the
item check with exit 0, the line `loop: record-version record-kind.flake · 1 · 414adfe6` and no
refusal line.

No help page moves. `help/loop.md` states the pinning rule and lists no row.

### Files touched (estimate)

- `tools/loop/loop.toml`

## 5. Acceptance criteria

- **AC1** — When `python tools/loop/loop_items.py check` runs in this tree, it exits 0, prints
  `loop: record-version record-kind.flake · 1 · 414adfe6` and prints no line opening
  `loop: refused`.
  Red when: the row is absent, where the check exits 1 naming `record-kind.flake` as it does at the
  base, or its `fields` is not the kind's hash, where the check refuses the row.
  - `cost:` about ten seconds; it is the check verb over the tree, not the leg's self-test.
  - `figure:` PINNED. `414adfe6` was measured on 2026-12-02 at `build_records.py` blob
    `588abac68a35`, and the check re-derives it on every run.
- **AC2** — When `git diff --numstat 41554698f -- tools/loop/` runs, it prints one row, reading `5`,
  `0` and `tools/loop/loop.toml`.
  Red when: the diff removes a line of the definition, or touches a suite or checker of the kit.
  - `fixture:` nothing under `tools/loop/` differs between the base and this branch's tip today. A
    sibling unit that edits the kit first widens this diff, and the builder then reads the row for
    `tools/loop/loop.toml` alone.

## 6. Gates

The main loop observes two legs alone at the close, each by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`: `loop item kind` and `loop splice check`. Each owes exit 0 at the fix commit
and a `case(s)` figure on its summary line not below its base figure. The base figure of
`loop splice check` is 16, and `tools/loop/loop_items.py` declares 35 cases for `loop item kind`,
whose base run printed none. No agent pass runs either. The unit adds and moves no arm.

`loop item kind` · `loop splice check`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

The seam is the definition's own `[[record-version]]` table in `tools/loop/loop.toml`, read by
`tools/loop/loop_items.py#check_record_versions`; the unit adds a seventh row to it and builds
nothing. `tools/codebase-map/reuse_lookup.py "pin a typed record kind's version and field hash in
the loop definition"` named `read_definition` in `tools/loop/loop_lib.py` and `build_records`, the
two ends this table already joins. Recall returned `TOOL-dPlacedRequest-7` as the precedent and the
`dQuietDisk` leg tail as the earlier sighting.

Recall terms used: record-version record-kind flake loop.toml pinned typed kind fields hash item
returns
