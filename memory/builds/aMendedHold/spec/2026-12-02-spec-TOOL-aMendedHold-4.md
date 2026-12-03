# TOOL-aMendedHold-4 — the check-arms self-test builds two fixture trees under names it already used

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `check-arms selftest` dies with a `FileExistsError` before its last arms run, because its
suite asks for a fixture tree named `b12` twice. The suite gives the earlier pair of trees names of
their own, so every arm runs again and the leg is green alone.

## 2. Scope (IN)

- **S1** — The home-graded pair of budget trees in `tools/memory-tree/check-arms.py#cmd_selftest`
  takes the names `bh-control` and `bh-homed` in place of `b12` and `b13`. Observed by AC1.
- **S2** — No other line of the suite moves, so no arm is deleted, loosened or reworded. Observed by
  AC2.

## 3. Non-goals (OUT)

- `os.makedirs(t)` in `build_budget_tree` keeps refusing an existing directory. That refusal is what
  exposed the collision, and adding `exist_ok=True` would let two arms share one tree silently.
- No new gate over fixture names. The strict `os.makedirs` already reds the class on the first run.
- No kit version bump in this unit. `tools/govkit/govkit.py#cmd_epoch` reports a moved kit as owed
  at the lander, and this build lands nothing.
- An arm that reads red once the crash is gone is a new reading. It is recorded and parked, and it
  is not fixed inside this unit.

## 4. Design

**The cause, and where it sits: the suite.** `cmd_selftest` builds each budget fixture with
`build_budget_tree(name, ...)`, which runs `os.makedirs(os.path.join(base, name))` with no
`exist_ok` (`tools/memory-tree/check-arms.py@0eab798c1035:1652`). Two sites pass the same names.
The home-graded loop passes `b12` then `b13` (`tools/memory-tree/check-arms.py@0eab798c1035:1708`),
and the retirement-row arms later pass `b12` (`tools/memory-tree/check-arms.py@0eab798c1035:1737`)
and `b13` (`tools/memory-tree/check-arms.py@0eab798c1035:1741`). The second `b12` raises outside
any `arm` call, so the exception is not caught and the run ends there.

The retirement-row arms arrived with commit `3a7a51471` and the home-graded loop with commit
`e298f365f`, each green alone, and the two met in the tree. The product code the suite grades,
`cmd_check` and `cmd_report`, is not involved: the traceback is raised by the fixture builder
before either is called for the tree. The base reading is in
`memory/builds/aMendedHold/build/2026-12-02-build-TOOL-aMendedHold-1-alone-base-lines.md`.

**The fix.** Line 1708 becomes a loop over `("bh-control", False)` and `("bh-homed", True)`. The
loop body reads the name only as the directory name, so nothing else follows. The two new names
collide with no literal the suite passes today: the others are `b1` to `b11` with suffixes, `b12`,
`b13` and the `r`-prefixed refusal trees.

**What the fix restores.** At the base the run ends before the arms from line 1739 onward, so four
arms that exist in the file never print. After the fix they print, so the count of arm lines rises.

### Inventory

| Minted name | What it is |
|---|---|
| `bh-control` | fixture directory of the home-graded control arm |
| `bh-homed` | fixture directory of the home-graded receipt arm |

### Files touched (estimate)

- `tools/memory-tree/check-arms.py`

## 5. Acceptance criteria

- **AC1** — When `grep -c '"b12"' tools/memory-tree/check-arms.py` and
  `grep -c '"b13"' tools/memory-tree/check-arms.py` run, each prints `1`, and
  `grep -c '"bh-control"\|"bh-homed"' tools/memory-tree/check-arms.py` prints `1`.
  Red when: the home-graded loop still names `b12`, where the first two each print `2`, as they do
  at the base.
  - `figure:` PINNED. The base counts of `2` were measured on 2026-12-02 at blob `0eab798c1035`.
- **AC2** — When `git diff --numstat 41554698f -- tools/memory-tree/check-arms.py` runs, it prints
  one row reading `1`, `1` and the path.
  Red when: the diff adds, removes or rewords any other line, an `arm` call included.
  - `fixture:` the file is at blob `0eab798c1035` both at the base and at this branch's tip today,
    so the diff against the base is this unit's diff alone.

## 6. Gates

The main loop observes the leg alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`. It exited 1 at the base. It owes exit 0 at the fix commit, the line
`PASS — check-arms: all arms held`, and a count of lines opening `arm ok` or `arm FAIL` that is not
below the base log's count. No agent pass runs it. The unit adds and moves no arm.

`check-arms selftest`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-02 · initial draft.

## 9. Reuse audit

The seam is the suite's own fixture builder, `build_budget_tree` in
`tools/memory-tree/check-arms.py`, extended by nothing: the unit renames two arguments.
`tools/codebase-map/reuse_lookup.py "self-test fixture tree directory name created twice"` returned
general fixture helpers only, `remove_tree` and `write_fixture_files` among them, and none names
fixture trees for a suite, so no shared seam is skipped.

Recall terms used: check-arms selftest fixture tree budget ceiling family sidecar retirement
home-graded FileExistsError
