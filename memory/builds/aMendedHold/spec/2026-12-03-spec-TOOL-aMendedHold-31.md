# TOOL-aMendedHold-31 — the build harness suite seeds its layouts with the memory-tree kit's python files, and its leg's guard names that kit

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 30

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-31-red-fix-2.md](../build/2026-12-03-build-TOOL-aMendedHold-31-red-fix-2.md) | red-fix | — |
| [2026-12-03-build-TOOL-aMendedHold-31-widen-8.md](../build/2026-12-03-build-TOOL-aMendedHold-31-widen-8.md) | widen | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing review's item M1 (`2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1`) found that
TOOL-aMendedHold-28's `seed_slug_grammar` copies four hand-named memory-tree files. Nothing trips when
that list goes stale, because the leg's guard names no memory-tree path. This unit makes the copy
derive from the kit and names the kit in the guard, so the next sibling the slug-class export reaches
is copied without an edit, and a memory-tree change selects the leg on a scoped held-tier bar.

## 2. Scope (IN)

- **S1** — `seed_slug_grammar` in `tools/workflows/unattended-build.test.sh` copies
  `check-memory-hygiene.sh` and every `*.py` file of `$ROOT/$MT_KIT_DIR` into the directory it is
  given, and names no module. Observed by AC1 and AC2.
- **S2** — Both callers call `seed_slug_grammar` before they write their checklist stub, so the stub
  `gotchas.py` is what the layout holds after the copy, not the kit's real catalogue. Observed by AC3.
- **S3** — The comment above `seed_slug_grammar` says what the derived copy does not catch, in place
  of the sentence that a fifth import reds every layout arm. Observed by AC2.
- **S4** — The `[[exempt_leg]]` row of `unattended-build self-test` in `tools/govkit/registry.toml`
  gains `{prefix}/memory-tree/` in its `guard`, and `tools/gate-legs.json` is re-rendered from it.
  Observed by AC4.
- **S5** — The leg reads alone as it read at TOOL-aMendedHold-28's close: no arm newly fails, and the
  arm count is not lower. Observed by AC5.

## 3. Non-goals (OUT)

- No change to `GATE_SELFTESTS=changed` selection. Under that mode a leg a govkit entry owns selects
  by that entry's shipped sources plus its suite file, and its guard is not read
  (`tools/run-gates/run-gates.sh@4d21462399e0:3447`, the `ents` branch, against the guard fallback
  at `:3451`). `govkit.py shipped` names the `review-harness` entry as this suite's owner, and that
  entry's epoch sources hold no memory-tree path. So the review's suggested probe, that a
  changed-mode run selects the leg, reads negative after this unit. The runner already states this
  gap as not checked (`:3380`). Making a selection set follow a suite's sibling-kit reads is a
  runner change and a separate unit.
- No left-shift gate. The review's proposed arm, that every sibling-kit path a held suite copies sits
  under that leg's guard, is a new gate and a separate unit. This build's roster holds none.
- No edit to the by-design layout's copy of `gotchas.py` and `tree_lib.py`
  (`tools/workflows/unattended-build.test.sh@1fcec07007eb:2822`). It replaces the stub with the real
  catalogue on purpose, and the seed makes its `tree_lib.py` redundant, not wrong.
- No fix of the `DGR10` arm, which the owner-decision record lists as red at TOOL-aMendedHold-28's
  close on a cause not diagnosed.
- No arm is added, deleted, skipped or reworded, and no ceiling, budget or floor moves.

## 4. Design

### The reading

`seed_slug_grammar` copies `check-memory-hygiene.sh`, `id_grammar.py`, `tree_lib.py` and
`backlog.py` (`tools/workflows/unattended-build.test.sh@1fcec07007eb:2490`). `build_layout` calls it
after it writes the checklist stub (`:2526`), and the space-override arm does the same (`:2701`). The
closure is not visible to a static walk: `id_grammar.py` reaches `tree_lib` through `load_sibling`,
which is `importlib.import_module` on a computed name
(`tools/memory-tree/id_grammar.py@d5560e1d4a30:332`), and `tools/memory-tree/import_walk.py`
skips a computed dynamic name. A list derived by that walk would miss the same edge the hand list
misses.

The leg's guard is `{prefix}/workflows/`, `{prefix}/roles/handoff.py`, `{prefix}/roles/roles_lib.py`
and `{prefix}/hooks/scratch-guard.js` (`tools/govkit/registry.toml@f7deadab304d:1652`, rendered at
`tools/gate-legs.json@b7f9aa79581d:3896`). The suite reads the memory-tree kit in three places: the
seed, the by-design copy, and a whole-kit `cp -r` for two fixture trees
(`tools/workflows/unattended-build.test.sh@1fcec07007eb:3065` and `:3284`). On a bar run with
`GATE_SELFTESTS=1`, a leg whose guard matches no moved path is skipped
(`tools/run-gates/run-gates.sh@4d21462399e0:3688`). A memory-tree edit therefore skips this leg there.

### Product or suite

Both defects sit outside product code. The hand list is in the suite. The guard is the leg's own
declaration in the deployer's registry, and it under-states what the suite reads.

### The fix

`seed_slug_grammar <dir>` becomes one copy of `"$ROOT/$MT_KIT_DIR/check-memory-hygiene.sh"` and
`"$ROOT/$MT_KIT_DIR"/*.py` into `<dir>`. This is the derivation TOOL-aMendedHold-20 used for the same
cause (`tools/check-dead-paths.test.sh@2485f03009e1:138`). The kit holds no test module among its
`*.py` files today, so the glob copies kit modules only.

The callers move the call ahead of the stub. A probe on 2026-12-03 showed why the order matters: the
kit's `gotchas.py` is one of the copied files, and the flat layout's arm `GH28 ...printing the
checker's SKIP line` (`tools/workflows/unattended-build.test.sh@1fcec07007eb:2820`) owes the SKIP the
checker prints only for a catalogue with no by-design block
(`tools/workflows/check_by_design_parity.py@ecca2c63263c:234`). Seeding first and writing the stub
second keeps the stub.

The comment above the function says the copy follows the kit's own modules. It also says what the
copy does not see: a module outside the kit, or a non-python file the export comes to read.

The registry row's `guard` gains `{prefix}/memory-tree/`, the directory, because the suite copies
the whole kit. `python tools/run-gates/leg_factory.py --write` re-renders `tools/gate-legs.json`. The
row hash changes, so the next changed-mode run executes the leg once with `its manifest row changed`.

The brief forbids a new guard without the owner's approval, because a guard skips a leg. This edit
widens an existing guard, so the leg is skipped on fewer diffs. The owner's ask of 2026-12-03 to fix
the closing review's findings covers the review's own fix, and this is that fix.

### The probe

On 2026-12-03 a scratch copy of the kit got a sixth module, `zz_probe_sibling.py`, and
`id_grammar.py`'s `read_slug_policy` got a `load_sibling` call to it. PINNED, measured on node `a`.

| Copied into the directory | `id_grammar.py --print slug-class` |
|---|---|
| the four files `seed_slug_grammar` names today | exit 1, `ModuleNotFoundError: No module named 'zz_probe_sibling'` |
| the hygiene script and every `*.py` of the kit | exit 0, prints the class |

### Alternatives rejected

- Deriving the list with `tools/memory-tree/import_walk.py`. It cannot see a `load_sibling` reach,
  which is the edge the review names.
- Copying the whole kit with `cp -r`, as `:3065` does. The derived `*.py` copy is enough for the
  export, and `cp -r` brings `__pycache__` and the kit's other files into every layout.
- Naming the five files the closure reads in the guard. A guard list is a second hand list of the
  same closure, and the suite reads the whole kit elsewhere anyway.

### Files touched (estimate)

- `tools/workflows/unattended-build.test.sh`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp alone, since `tools/gate-legs.json`
  is on its watch line

## 5. Acceptance criteria

- **AC1** — When a probe script cuts `seed_slug_grammar` alone out of the suite, points `MT_KIT_DIR`
  at a scratch copy of `tools/memory-tree` that holds a planted `zz_probe_sibling.py` and a
  `load_sibling("zz_probe_sibling")` call in `read_slug_policy`, calls the function on an empty
  directory of a fixture repository, and runs `python id_grammar.py --print slug-class <fixture root>`
  in that directory, the command exits 0 and prints one non-empty line.
  Red when: the function copies a named list, where the command exits 1 on `ModuleNotFoundError`,
  the reading in section 4.
  - `fixture:` a fixture repository and the scratch kit under `%TEMP%` with a short name; the tree
    holds neither.
- **AC2** — When `sed -n '/^seed_slug_grammar()/,/^}/p' tools/workflows/unattended-build.test.sh`
  runs, its output holds `*.py` and holds none of `id_grammar.py`, `tree_lib.py` or `backlog.py`,
  and `grep -c 'A fifth import in that closure' tools/workflows/unattended-build.test.sh` prints 0.
  Red when: the four-name `cp` or the old comment survives.
- **AC3** — When `grep -n 'seed_slug_grammar "' tools/workflows/unattended-build.test.sh` runs, it
  prints two lines, and on each the call stands before the `printf` that writes the stub.
  Red when: a call follows its stub, where the kit's real `gotchas.py` replaces the stub.
- **AC4** — When `python tools/run-gates/leg_factory.py --check` runs it exits 0, and a probe that
  reads the `unattended-build self-test` row of `tools/gate-legs.json`, puts `tools` for `{prefix}`,
  and applies the runner's guard rule to `tools/memory-tree/id_grammar.py` reports a hit.
  Red when: the registry row is edited and the manifest is not re-rendered, where `--check` exits 1,
  or the guard holds no memory-tree path, where the probe reports no hit.
- **AC5** — When the leg `unattended-build self-test` runs alone at the fix commit, the only line
  opening `FAIL` is the `DGR10` arm, its count line reads at least 1642 arms, and the lines
  `ok   GH28 ...printing the checker's SKIP line` and
  `ok   PV-AC4 a tracked override holding a space is refused` are present.
  Red when: any other line opens `FAIL`, or the stub was overwritten and the SKIP arm fails.
  - `permission:` the main loop runs the leg, under the owner's typed slow-suite opt-in; a role
    agent runs no suite.
  - `cost:` about 190 s (PINNED) alone, measured 2026-12-03 by TOOL-aMendedHold-28.
  - `figure:` PINNED. 1642 is the count the owner-decision record quotes for TOOL-aMendedHold-28's
    fix reading of 2026-12-03.

## 6. Gates

The main loop reads the leg alone at the close, under the owner's typed opt-in, by its argv in
`tools/gate-legs.json` with `{prefix}` as `tools`, and both readings land under `build/`. The unit
adds and moves no arm.

`unattended-build self-test` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test` · `gate-leg conformance` · `run-gates gov canary` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `measure-legs selftest` · `run-gates canary` · `policy fixtures` · `memory hygiene` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft, from the closing review's item M1.

## 9. Reuse audit

The seam is the suite's own `seed_slug_grammar`, rewritten in place, and the derivation
TOOL-aMendedHold-20 landed for the same cause in `tools/check-dead-paths.test.sh`, a kit
directory's `*.py` copied whole. The guard half extends the existing `[[exempt_leg]]` row through
`tools/run-gates/leg_factory.py`, the manifest's one renderer. `tools/codebase-map/reuse_lookup.py
"a self-test fixture copies every python module of a sibling kit instead of a hand-named list"`
ranked `resolve_kit_dir` first, the resolver the suite's `MT_KIT_DIR` comes from. It named no
helper that copies a kit's modules, so no shared helper fits; the copy is one line.

Recall terms used: held suite guard sibling kit fixture seed_slug_grammar memory-tree import closure
gate-legs registry exempt_leg
