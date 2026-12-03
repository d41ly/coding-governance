# TOOL-aMendedHold-17 — the codebase-map adopter suite's fixture repo carries the memory-tree kit the map requires

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 16

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `codebase-map adopter e2e` fails two arms, `4 documented-path` and `6 happy-path`, because
their fixture repo holds the codebase-map kit alone and the kit now imports the memory-tree kit it
requires. The suite's fixture builder installs the memory-tree kit beside the kit under test, as an
install does, so both arms adopt again.

## 2. Scope (IN)

- **S1** — `tools/codebase-map/adopt-codebase-map.test.sh#mkrepo` copies the memory-tree kit beside
  the kit it installs, at the directory `memory-tree`, from the directory `map_lib.MEMORY_TREE_DIR`
  names for the kit under test. Observed by AC1.
- **S2** — The suite derives that directory, its `MT` variable, once, above the first `mkrepo` call.
  Arms 7 and 8 drop their own copy line, because `mkrepo` now does it. Observed by AC2.
- **S3** — Arm 6's liveness still holds over the new fixture: the gate the adoption installs is
  green as adopted and red on an unclaimed new module. Observed by AC3.
- **S4** — The leg runs with no arm failed. Observed by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/codebase-map/map_lib.py`, `tools/codebase-map/adopt-codebase-map.sh` or
  `tools/codebase-map/kit.toml`. The kit's requirement is deliberate, and its refusal names what is
  missing and where it looked.
- No change to what any arm asserts. Arm 7 keeps its check that the memory-tree kit sits beside the
  kit under test.
- No change to arm 5's fixture, which is not built by `mkrepo` and passes at the base.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The base record holds the leg's failing lines: arms 4 and 6 read `adoption failed` on a traceback
ending `map_lib.MapError: codebase-map requires the memory-tree kit's coverage_join.py: no
memory-tree kit holding coverage_join.py in this install`. The message names the three places
looked, all inside the arm's fixture.

`map_lib.py` resolves the memory-tree kit at import and raises that error where no such kit is
found (`tools/codebase-map/map_lib.py@b732f517ba48:1285`). The kit's descriptor declares the
requirement (`tools/codebase-map/kit.toml@d2e493fb09a2:8`). The import arrived with commit
9cb93347d, PLAY-dOrderedCharter-19, which moved the coverage join into the memory-tree kit.

`mkrepo` builds each arm's fixture from the codebase-map kit, a source module and an extractor
(`tools/codebase-map/adopt-codebase-map.test.sh@82c6101fea42:295`). It installs no memory-tree kit.
Arms 7 and 8 copy one in themselves
(`tools/codebase-map/adopt-codebase-map.test.sh@82c6101fea42:499`,
`tools/codebase-map/adopt-codebase-map.test.sh@82c6101fea42:538`), and both pass at the base. Arms 4
and 6 do not, and they are the two that reach the map's Python with a conf in place.

Arms 1 to 3 never reach that import: arm 1 and arm 2 are refused first, and arm 3 stops at the
conf's creation. Arm 5 passes on the conf's presence.

A probe on 2026-12-03 built arm 4's fixture twice in a scratch repository, by `mkrepo`'s own steps
with the example conf copied first. Without the memory-tree kit the adopter exited 1 on the same
`MapError`. With `tools/memory-tree` copied beside the kit it exited 0, every `.py` path the
scaffolded map README names existed, and the README held the prefixed digest command. PINNED,
measured 2026-12-03 on node `a`.

### Product or suite

The defect is in the suite. An install of the codebase-map kit brings the memory-tree kit, which the
descriptor states and arm 7's own comment repeats. Two arms kept a fixture no install produces, and
the product refuses that fixture by name.

### The fix

The `MT` derivation moves from arm 7 to the line after `PY` is resolved, unchanged. `mkrepo` gains
one copy after it installs the kit:

```bash
cp -r "$MT" "$(dirname "$_kd")/memory-tree" || return 1
```

Arms 7 and 8 lose their own `cp -r "$MT"` lines. The copy in `mkrepo` is not silenced, so a fixture
that cannot be built says so where the arms' own copy sent its error to the null device.

Every fixture `mkrepo` builds then holds both kits. Arms 1 to 3 are refused or stop before the
map's Python runs, so the added directory changes none of their readings: arm 1 and arm 3 read the
conf alone, and arm 2 reads the conf and the directory `memory` at the fixture root.

A second probe on 2026-12-03 ran arm 6's steps over such a fixture. The first adopt exited 1 by
design, the second exited 0 and printed `Adopted.`, the installed gate exited 0, and after a new
unclaimed module was written it exited 1. PINNED, measured 2026-12-03 on node `a`.

No help page moves: no page under `help/` names this suite's fixture.

### Alternatives rejected

- A copy line in arms 4 and 6 alone. That is the third and fourth copy of one line, and the next
  arm built on `mkrepo` would start red.
- Making the map import the join lazily so an install with no memory-tree kit adopts. That loosens
  a requirement the descriptor declares.

### Files touched (estimate)

- `tools/codebase-map/adopt-codebase-map.test.sh`

## 5. Acceptance criteria

- **AC1** — When a scratch repository is built by `mkrepo`'s steps at the prefix `tools`, with the
  example conf copied to its root, `bash tools/codebase-map/adopt-codebase-map.sh --scaffold` exits
  0 there, and the directory `tools/memory-tree` holds `coverage_join.py`.
  Red when: `mkrepo` installs no memory-tree kit, where the adopter exits 1 on `MapError`, the base
  reading.
  - `fixture:` the repository goes under `%TEMP%` at a short name, never inside the worktree.
- **AC2** — When `grep -c 'cp -r "$MT"' tools/codebase-map/adopt-codebase-map.test.sh` runs, it
  prints `1`, and that line sits inside `mkrepo`.
  Red when: an arm keeps a copy line of its own, or `mkrepo` holds none.
  - `figure:` PINNED. The base file holds 2, read 2026-12-03.
- **AC3** — When arm 6's steps run over the AC1 fixture built without the conf, the second adopt
  prints `Adopted.`, the gate file the conf names exits 0, and it exits 1 after a second module is
  written beside the fixture's first.
  Red when: the gate stays green on the new module.
- **AC4** — When the leg `codebase-map adopter e2e` runs alone at the fix commit, it exits 0 and
  prints `PASS`, where the base run printed `2 arm(s) FAILED`.
  Red when: any line reads `arm FAIL`.
  - `permission:` the main loop runs the leg under the owner's typed opt-in; a role agent runs no
    suite.
  - `figure:` DERIVED. The count of `arm ok` lines is read from the two runs' logs, and the fix
    run's is two above the base run's.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json` with
`{prefix}` as `tools`: exit 1 at the base and exit 0 at the fix commit, with two more `arm ok` lines
and none fewer. Both readings land under `build/`. The suite carries the slow-suite block, so the
run needs the owner's typed opt-in. The unit adds and moves no arm: arms 4 and 6 are red at the base
and are the regression arms. The suite's path also trips the guards of the other two legs named
below, which the close's bar runs and this unit does not move.

`codebase-map adopter e2e` · `codebase-map gate coverage` · `codebase-map kit selftest`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is `tools/codebase-map/adopt-codebase-map.test.sh#mkrepo`, the suite's one fixture
builder, and the suite's own `MT` derivation, which arms 7 and 8 already use; the unit moves one
line and one copy into the builder and builds nothing. `tools/codebase-map/reuse_lookup.py "an
adopter fixture copies the required sibling kit beside the kit under test"` ranked
`resolve_kit_dir`, the resolver `MT` is already read through. Recall returned
PLAY-dOrderedCharter-19 for the join's move into the memory-tree kit.

Recall terms used: resolve_python floor probe deadpy coverage_join requires memory-tree
extract_runner_function run_bash no-govkit leg_factory intake apply
