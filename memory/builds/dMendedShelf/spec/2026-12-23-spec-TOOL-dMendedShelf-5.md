# TOOL-dMendedShelf-5 — a counted pin's upgrade step makes the home directory its seed needs

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-dCalibratedLens-52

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
| [2026-12-24-prompt-TOOL-dMendedShelf-5-fold-2.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-5-fold-2.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

The upgrade walk stops at `memory-tree/row-duplicate-pin-to-ledger`, because the seed refuses a home
whose directory does not exist and release-0 has no `memory/project`. An adopter upgrading from a
release that old meets the same refusal, so the defect is the step's. This unit makes the step create
the directory its seed writes into.

## 2. Scope (IN)

- **S1** — For a COUNTED pin, `tools/govkit/steps/conf_pins_to_ledger.py#cmd_up` creates the parent
  directory of the population's home before `derive_seeded_home` runs the seed, when that directory is
  absent. Observed by AC1.
- **S2** — The step's down and witness stay as they are. A down after S1 leaves the created directory
  empty, which git does not track and the walk's `derive_tree_digest` does not read, since it hashes
  files only. Observed by AC2.
- **S3** — The module's docstring states that the up creates the home's directory and that the down
  leaves it empty. Observed by AC3.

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

The step already knows the home: `reg.home`, read through the ledger factory. S1 adds one
`mkdir(parents=True, exist_ok=True)` on `(target / reg.home).parent` inside `cmd_up`'s COUNTED branch,
before the seed. The write that follows, `tools/memory-tree/convert_registry.py#write_after`, calls
`tools/memory-tree/legacy_ledger.py#_write_atomic`, which makes a sibling temp file and needs the
directory too, so one `mkdir` serves both. A FOLDED or UNSEEDED pin writes no home and gets no directory.

The refusal was reproduced on 2026-12-23 against a scratch repository holding `.memory-tree.conf`
with `ROW_DUPLICATE_PIN`, the memory-tree kit's `kit.toml` and no `memory/project`. That reading is
PINNED to blob `3f2c3ea1`. With the directory present, that thin repository's seed still refused, for
a reason the release-0 tree does not share, so AC1 is observed on the walk's own fixture.

### Files touched (estimate)

- `tools/govkit/steps/conf_pins_to_ledger.py`
- `tools/govkit/govkit.py` — `KIT_GOVKIT_VERSION`, where the kit epoch leg asks a bump
- `memory/builds/dMendedShelf/build/2026-12-23-build-TOOL-dMendedShelf-5-1-acceptance-ledger.md` —
  the pass commit's record evidencing AC1 to AC3

### Alternatives rejected

- The seed creating its home's directory. That reverses `TOOL-dWitnessedBar-47`'s recorded contract
  for every caller, to serve one.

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
  passes `memory-tree/row-duplicate-pin-to-ledger` with exit 0 for that step. At BASE it stops there
  printing `no directory memory/project`.
  Red when: the `mkdir` sits outside the COUNTED branch or after the seed.
  cost: minutes, since the case clones gov at the pin and applies release-0.
  fixture: the walk refuses an engine file that differs from HEAD, so it runs on a committed tree.
- **AC2** — When `python tools/govkit/upgrade_walk.py --case down` runs at the same commit, the case's
  tree compare passes over the step's down.
  Red when: the down leaves a file behind or the compare reads directories.
  cost: minutes, as AC1.
- **AC3** — When `grep -n "directory" tools/govkit/steps/conf_pins_to_ledger.py` runs, the docstring's
  up paragraph names the directory the up creates and the down leaves.
  Red when: the docstring still describes the up as writing only the three paths.

## 7. Gates

`upgrade-walk` · `govkit selftest` · `recall floor` · `recall floor arms` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/govkit/upgrade_walk.py · covers AC1 AC2 · the BASE step, its up seeding into an absent directory · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 Files touched · §7 · folds `2026-12-23-build-TOOL-dMendedShelf-5-deviation-9`;
  Files touched gains the acceptance ledger that evidences AC1 to AC3, and §7 gains `recall floor`,
  the leg whose `memory/` guard that path trips.

## 10. Reuse audit

No existing seam fits beyond the step's own `cmd_up`, which already reads the home through the ledger
factory; nothing new is built. The refusal's owner is
`tools/memory-tree/legacy_ledger.py#check_home_admitted`, read and left unchanged. No reuse scout
record exists for this build, and the recall probe returned only the held-red ask filings, which is
the evidence.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
