# TOOL-dMendedShelf-5 — a counted pin's upgrade step makes the home directory its seed needs

**Status:** CLOSED · rev-3 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-dCalibratedLens-52

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-5-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-5-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dMendedShelf-5-deviation-28.md](../build/2026-12-23-build-TOOL-dMendedShelf-5-deviation-28.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-5-deviation-29.md](../build/2026-12-23-build-TOOL-dMendedShelf-5-deviation-29.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-5-deviation-30.md](../build/2026-12-23-build-TOOL-dMendedShelf-5-deviation-30.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-5-deviation-9.md](../build/2026-12-23-build-TOOL-dMendedShelf-5-deviation-9.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-5-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-5-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-5-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-5-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-5-bar-fix-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-5-bar-fix-brief.md) | research | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-5-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-5-fold.md) | research | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-5-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-5-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-5-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-5-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-5-fold-2.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-5-fold-2.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The upgrade walk stops at `memory-tree/row-duplicate-pin-to-ledger`, because the seed refuses a home
whose directory does not exist and release-0 has no `memory/project`. An adopter upgrading from a
release that old meets the same refusal, so the defect is the step's. This unit makes the step create
the directory its seed writes into.

## 2. Scope (IN)

- **S1** — Each COUNTED pin's landed `<entry>/<pin>-pin-to-ledger` row is retired in
  `tools/govkit/registry.toml` to a `-2` successor, declared in the memory-tree and codebase-map
  descriptors. Each successor's up is a new program, `tools/govkit/steps/conf_pins_home_dir.py#cmd_up`:
  where the conf holds the key, it creates the parent directory of the population's home when that
  directory is absent, then runs the predecessor's up, `tools/govkit/steps/conf_pins_to_ledger.py#cmd_up`,
  unchanged. `conf_pins_to_ledger.py` stays at its BASE blob `3f2c3ea1`. Observed by AC1.
- **S2** — Each successor's down and witness are the predecessor's verbs, over the predecessor's
  before-image. A down after S1 leaves the created directory empty, which git does not track and the
  walk's `derive_tree_digest` does not read, since it hashes files only. Observed by AC2.
- **S3** — The docstring of `conf_pins_home_dir.py` states that its up creates the home's directory
  and that a down leaves it empty; the frozen program keeps its BASE docstring. Observed by AC3.

## 3. Non-goals (OUT)

- `tools/memory-tree/legacy_ledger.py#check_home_admitted`, whose `no directory <parent>` refusal is
  `TOOL-dWitnessedBar-47`'s contract: the seed never creates a directory.
- The walk's fixture. Adding `memory/project` to release-0's seed layer would hide the defect an
  adopter meets.
- Any later step the walk reaches once this one passes. A red there is classed by the build README's
  rule and is its own mechanism.

### Edges

none

## 4. Design

The held log reads `conf-pins-to-ledger: up refused · the seed of row-duplicates did not arm it, so the
key and its row stay in place: unarmed row-duplicates no directory memory/project`. The seed is
`legacy_ledger.py seed --population row-duplicates`, run by `derive_seeded_home` with the target as
its working directory (`tools/govkit/steps/conf_pins_to_ledger.py@3f2c3ea1:143`). Its refusal is
`check_home_admitted`'s last arm (`tools/memory-tree/legacy_ledger.py@af0f4873:621`).

The predecessor program cannot take the fix. `tools/govkit/upgrade_steps.py#check_frozen` reds an
edited byte of any program a landed row's argv names, and seven landed rows name
`conf_pins_to_ledger.py`, so the correction ships as new steps. A new row orders after every landed
row (`tools/govkit/upgrade_steps.py#read_steps`), so a successor alone would still meet the landed
row's refusal first. Retiring the three landed COUNTED rows takes them out of the live rows the walk
orders, and their `-2` successors run as unlanded rows after every landed row.

The new up reads the home as the predecessor does, through `read_registration` and the ledger
factory, and runs one `mkdir(parents=True, exist_ok=True)` on its parent before it calls the
predecessor's `cmd_up`. The write that follows the seed, `tools/memory-tree/convert_registry.py#write_after`,
calls `tools/memory-tree/legacy_ledger.py#_write_atomic`, which makes a sibling temp file and needs the
directory too, so one `mkdir` serves both. A conf without the key gets no directory, and the
predecessor's up writes nothing. A key that is not a COUNTED pin is a usage error, exit 2.

The refusal was reproduced on 2026-12-23 against a scratch repository holding `.memory-tree.conf`
with `ROW_DUPLICATE_PIN`, the memory-tree kit's `kit.toml` and no `memory/project`. That reading is
PINNED to blob `3f2c3ea1`. With the directory present, that thin repository's seed still refused, for
a reason the release-0 tree does not share, so AC1 is observed on the walk's own fixture.

### Files touched (estimate)

- `tools/govkit/steps/conf_pins_home_dir.py` — new: the `-2` successors' up
- `tools/govkit/steps/conf_pins_to_ledger.py` — restored to blob `3f2c3ea1`, unchanged against BASE
- `tools/govkit/registry.toml` — three `[[retired]]` rows, each naming its `-2` successor
- `tools/memory-tree/kit.toml`, `tools/codebase-map/kit.toml` — the `-2` rows
- `tools/govkit/selftest.py` — one `STEP_RUN_EXEMPT` row for the new up
- `tools/memory-tree/README.md` — one sentence naming the successors
- `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-5-1-acceptance-ledger.md` —
  the pass commit's record evidencing AC1 to AC3

### Alternatives rejected

- The seed creating its home's directory. That reverses `TOOL-dWitnessedBar-47`'s recorded contract
  for every caller, to serve one.
- One `mkdir` inside the predecessor's `cmd_up`. The `step-rows-frozen` leg reds it, since landed
  rows name that program.

## 5. Production-readiness checklist

- security — the directory is the population's own home, read through the factory; no path is
  composed from input.
- perf / scale — N/A: one `mkdir` per COUNTED pin.
- error / empty / loading states — an existing directory is left as it is; a `mkdir` that fails
  raises, and the step refuses as it does for any other write.
- observability — the up's printed line is unchanged; it names each path it wrote.
- risks — an empty directory survives a down; S2 states why nothing reads it.
- testing — AC1 reads the walk's `up` case, red at BASE.
- migration — N/A: no stored shape moves; the step's own image is unchanged.
- user docs — `help/upgrade-steps.md` needs no change, since no step's surfaces move.

## 6. Acceptance criteria

- **AC1** — When `python tools/govkit/upgrade_walk.py --case up` runs at the unit's commit, the walk
  passes `memory-tree/row-duplicate-pin-to-ledger-2`, with `memory-tree/record-unbound-pin-to-ledger-2`
  and `codebase-map/dossier-decisions-empty-pin-to-ledger-2`, exit 0 for each, ordered as unlanded rows
  after every landed row. The retired `memory-tree/row-duplicate-pin-to-ledger` is not among the steps
  it runs. At BASE the walk stops at that retired id, printing `no directory memory/project`.
  Red when: the `mkdir` follows the predecessor's up, or a landed COUNTED row is left unretired, so
  the walk meets its refusal first.
  cost: minutes, since the case clones gov at the pin and applies release-0.
  fixture: the walk refuses an engine file that differs from HEAD, so it runs on a committed tree.
- **AC2** — When `python tools/govkit/upgrade_walk.py --case down` runs at the same commit, the case's
  tree compare passes over the step's down.
  Red when: the down leaves a file behind or the compare reads directories.
  cost: minutes, as AC1.
- **AC3** — When `grep -n "directory" tools/govkit/steps/conf_pins_home_dir.py` runs, the docstring's
  up paragraph names the directory the up creates and the down leaves, and
  `git diff e0f261ed -- tools/govkit/steps/conf_pins_to_ledger.py` prints nothing.
  Red when: the new program's docstring describes its up as only running the predecessor's, or the
  frozen program's docstring moved.

## 7. Gates

`upgrade-walk` · `govkit selftest` · `recall floor` · `recall floor arms` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `adopt instructions selftest` · `codebase-map gate coverage` · `codebase-map kit selftest` · `codebase-map adopter e2e` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/govkit/upgrade_walk.py · covers AC1 AC2 · the BASE step, its up seeding into an absent directory · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 Files touched · §7 · folds `2026-12-23-build-TOOL-dMendedShelf-5-deviation-9`;
  Files touched gains the acceptance ledger that evidences AC1 to AC3, and §7 gains `recall floor`,
  the leg whose `memory/` guard that path trips.
- rev-3 · 2026-12-24 · §2 · §4 · §7 · S1 · S2 · S3 · AC1 · AC3 · folds `2026-12-23-build-TOOL-dMendedShelf-5-deviation-28`,
  `2026-12-23-build-TOOL-dMendedShelf-5-deviation-29` and `2026-12-23-build-TOOL-dMendedShelf-5-deviation-30`;
  the fix ships as `-2` successor steps over a new program, the frozen program restored and the
  landed COUNTED rows retired; AC1 reads the successor ids; S3 and AC3 read the new program's docstring; §7 gains the legs whose guards the new Files touched
  paths trip.

## 10. Reuse audit

No existing seam fits beyond the step's own `cmd_up`, which already reads the home through the ledger
factory; nothing new is built. The refusal's owner is
`tools/memory-tree/legacy_ledger.py#check_home_admitted`, read and left unchanged. No reuse scout
record exists for this build, and the recall probe returned only the held-red ask filings, which is
the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
