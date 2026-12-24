# TOOL-dFurnishedOrders-61 — the ninth spec audit's 27 minors: each field of a `[[decline]]` row refused by shape at the one load, an empty deploy prefix documented and tested as `tools`, and the other 25 observed as units 47 to 60 leave them

**Status:** CLOSED · rev-3 · 2026-12-24 · node d · Tier-2 · base 8f5d36ad · streams tooling · order 33 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-61-deviation-611.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-61-deviation-611.md) | deviation | — |
| [2026-10-27-build-TOOL-dFurnishedOrders-61-round9-fix-return.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-61-round9-fix-return.md) | research | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 |
| [2026-12-23-build-TOOL-dFurnishedOrders-61-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-61-1-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-877.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-877.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-878.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-878.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-879.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-879.md) | deviation | — |
| [2026-10-27-prompt-TOOL-dFurnishedOrders-61-round9-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dFurnishedOrders-61-round9-fix-brief.md) | research | — |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.md) | research | TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-60 |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-61-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-61-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-61-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-61-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-61-last-folds.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-61-last-folds.md) | research | — |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-8 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-59-spec-audit-round1.md`)
converged with 27 confirmed findings by raw id: 13 MEDIUM and 14 LOW, and no blocker or high.
BUILD-METHOD M4 batches every minor into one unit (§8 F1). A finding the report merged into an item
takes its own scope item, at the severity its item gives it (`review-shape` line: medium 13, low 14).
The skeptic re-graded id 28 from medium to low, and it stays at the grade its item L1 carries.

| Report item | Report id | Severity | Lands on | Scope item |
|---|---|---|---|---|
| M1 | 1 | MEDIUM | unit 60 AC6, S7 | S1 |
| M1 | 9 | MEDIUM | unit 60 AC6; unit 57 S2 | S2 |
| M1 | 27 | MEDIUM | unit 60 AC5, AC6 | S3 |
| M2 | 2 | MEDIUM | unit 60 S10, AC9 | S4 |
| M3 | 3 | MEDIUM | unit 60 AC20 | S5 |
| M3 | 10 | MEDIUM | unit 60 AC20 | S6 |
| M4 | 13 | MEDIUM | unit 59 S1 | S7 |
| M5 | 12 | MEDIUM | unit 59 S2, §4, AC3 | S8 |
| M5 | 19 | MEDIUM | unit 59 AC3 | S9 |
| M6 | 11 | MEDIUM | unit 60 S2, AC2; unit 54 S1 | S10 |
| M7 | 22 | MEDIUM | unit 60 S14, §4, §5, F3 | S11 |
| M8 | 18 | MEDIUM | unit 60 S15, F2; unit 48 S25, S26 | S12 |
| M9 | 29 | MEDIUM | unit 60 S15, §5, AC14 | S13 |
| L1 | 28 | LOW | unit 60 S10, AC9 | S14 |
| L2 | 4 | LOW | unit 60 S12, AC12 | S15 |
| L3 | 5 | LOW | unit 60 §4 Migration | S16 |
| L3 | 14 | LOW | unit 60 §4 Migration | S17 |
| L4 | 6 | LOW | unit 59 S1, S2, AC1 | S18 |
| L5 | 7 | LOW | unit 59 AC3 | S19 |
| L5 | 31 | LOW | unit 59 S2, AC3 | S20 |
| L6 | 15 | LOW | unit 60 S14, §4, F3 | S21 |
| L7 | 16 | LOW | unit 60 S19, AC17 | S22 |
| L8 | 17 | LOW | unit 60 AC15 | S23 |
| L9 | 20 | LOW | unit 60 S12, S13 | S24 |
| L10 | 24 | LOW | unit 60 §4 Files touched | S25 |
| L11 | 25 | LOW | unit 60 S15, §4, §5 | S26 |
| L12 | 30 | LOW | unit 60 AC14, §7 | S27 |

## 2. Scope (IN)
Each item is read against `27ef06cc6e`, where units 41 to 52 and 57 are landed. "Held" means the item stands
there; "Gone" means the fault it names is no longer there. Either way the pass owes the item's observation alone.
"Left" names what is still to build: S11 and S13. An item that rests on unit 60's `check_deploy_shapes` says so. No
landed criterion reads false there, so no ledger owes an AMENDED answer.

### The reach's population (M1)

- **S1** — id 1. A `NEAR` line never counts as reach. Held; the pass owes its observation alone. Unit 57 reads the
  hits and the stale rows of the checker's plain run, which prints no `NEAR` line. Observed by AC1.
- **S2** — id 9. No waiver row is keyed to a token only a `NEAR` line prints. Held; the pass owes its observation
  alone: such a row would print as stale, and `memory/project/spec-token-waivers.txt` holds none. Observed by AC1.
- **S3** — id 27. The status filter is seen to matter. Gone; the pass owes its observation alone. Unit 57 builds no
  reader, so no filter is left to take out. The status is seen on a spec dated before `SPEC_GUARD_LEGS_CUTOFF`, which
  prints the token as `NEAR`. Observed by AC1.

### The landing rule's range and reach (M2, L1)

This unit owns the walk; units 58 S25 and 60 S10 point here.

- **S4** — id 2. The walk's range has no merge in it. Held as a rule; the pass owes its observation alone. The range is
  `git rev-list --no-merges ec8714d53a..<tip>` (§8 F8). A merge read against its first parent shows the merged pass's
  rows as its own gain, as the merges of units 46, 48 and 50 do. Observed by AC2.
- **S14** — id 28. The landing rule is keyed on the reach. Held as a rule; the pass owes its observation alone. A
  commit of S4's range whose `govkit selftest` guard gains a row owes one waiver row and one ask per hit the
  checker's plain run prints there for another build's spec, and none where it prints none. No commit of the range
  gains one at `27ef06cc6e`. Where a later pass does, the main loop runs the checker over that commit, since the
  whole-tree run is refused to a builder. Observed by AC2.

### One frozen parse (M3)

- **S5** — id 3. The comparison reads one frozen input. Gone; the pass owes its observation alone: unit 60 S22 moves
  no parse, so no reading before and after is compared. Observed by AC3.
- **S6** — id 10. Old and new parse, one input, one instant. Gone with S5; the pass owes its observation alone.
  Observed by AC3.

### The guard fixture's spelling (M4, L4)

These, and the four of the next group, read the landed functions unit 59's planted case runs through.

- **S7** — id 13. The rows are matched as resolved. Held; the pass owes its observation alone. `derive_guard_misses`
  hands the guard to `derive_trigger` of `tools/run-gates/precommit.py` before the match, so a raw row
  that spells the roles kit's `kit.toml` under the `{prefix}` token is matched as `tools/roles/kit.toml`. Observed by AC4.
- **S18** — id 6. A case is written in the raw spelling. Held; the pass owes its observation alone: each landed case
  edits the raw list and hands it over, and none reads a resolved row. Observed by AC4.

### The trip rule's one object (M5, L5)

- **S8** — id 12. One binding for the trip rule. Held; the pass owes its observation alone. The suite calls
  `check_guard_trips` once, inside `derive_guard_misses`, on the module `load_catalog_module` returns, and never the
  one of `tools/memory-tree/design_lib.py`. Observed by AC5.
- **S9** — id 19. A changed rule is seen by the arm. Held; the pass owes its observation alone: with that module's
  function replaced by one that also matches the other way, the arm's answer moves. Observed by AC5.
- **S19** — id 7. The probe holds the object the arm calls. Gone as written; the pass owes its observation alone. No
  checker and no `design_lib` is registered for the arm. `load_catalog_module` runs the module anew on each call, so a
  probe replaces what that loader answers. Observed by AC5.
- **S20** — id 31. What the patched run asserts. Gone as written; the pass owes its observation alone. No `DEAD PROBE`
  line tells a rule that matches both ways. The home missing from the answer does. Observed by AC5.

### A root with no registry (M6)

- **S10** — id 11. A registry-less root is named. Gone; the pass owes its observation alone.
  `check_selftest_guard_inputs` takes no root and resolves no path for a checker, and the suite it closes has already
  read gov's registry. Observed by AC6.

### An empty prefix and its consumers (M7, L6)

- **S11** — id 22. An empty deploy prefix means `tools`, in the runbook and in the matrix. Left, whole:
  - `WIRE-INTO-PROJECT.md`, under **Definitions**, says the `<prefix>` of a root install is empty and that `prefix` in
    `deploy.toml` takes the same value, while `target_context` reads an empty `prefix` as `tools`. The pass makes it say
    that `deploy.toml` names the prefix of a prefixed install, that an empty or absent `prefix` there means `tools`, and
    so that `deploy.toml` cannot express a root install (§8 F3).
  - `tools/govkit/matrix.py` writes `prefix` into five fixture descriptors from `PFX`, the prefix its own checkout
    uses, and expects the kits at the same place. Run from a root install, `PFX` is empty, the kits land under `tools/`
    and each such expectation is wrong. The pass adds `derive_target_prefix(pfx)`, which answers `pfx` where it is not
    empty and `tools/` otherwise. The five descriptors, and every path the matrix expects under a target `apply` wrote,
    are spelled through it. A path in a fixture gov stays on `PFX`.
  - `ROOT` of the same file is left as it was. It climbs two directories from the kit, which at a root install is the
    parent of the repository, so the arms that read gov's registry through it still fail there. The role-move arm does
    not read it, and holds at a root install with this change.

  No page under `help/` states what an empty `prefix` means. Observed by AC7.
- **S21** — id 15. An arm is cited for what it asserts. Gone; the pass owes its observation alone. Unit 60 S14 names
  `target_context` for the default, and quotes no arm for it. Observed by AC8.

### Every deploy key and row field, at one check (M8, M9, L11, L12)

- **S12** — id 18. One check, reached by every reader. Held once unit 60 S15 lands; the pass owes its observation
  alone. `tools/govkit/steps/retired_dispatch_args.py` reads a target's descriptor through `load_deploy`, so
  `check_deploy_shapes` needs one caller, and the shapes `target_context` refuses stay there. The one reader left on
  `load_toml` is the matrix, over descriptors it writes itself (§8 F2). Observed by AC9.
- **S13** — id 29. The row fields. Left: no `[[decline]]` field is shape-tested, at `27ef06cc6e` or by unit 60 S15. The
  pass extends `check_deploy_shapes`. Where present, `kit`, `dest`, `why`, `taken_as` and `consumed_into` are strings and
  `discharge` is a table, or it raises a `Refusal` naming the descriptor and `decline[<i>].<field>`, `<i>` counted from
  1. An absent field passes, since `decline_findings` reports the ones a row needs. At `27ef06cc6e` a list under `kit` or
  `dest` ends `check` and `plan --coverage` in a `Traceback`, a string under `discharge` ends the second in one, and
  `apply` runs over each.
  Observed by AC10.
- **S27** — id 30. A string where an array is read. Unit 60 S15 owns it: it tests an array as a `list` and a table as a
  `dict`. The pass owes the observation alone, over `inert = "x"` and `decline = "x"`. Observed by AC10.
- **S26** — id 25. The sibling reader's crash. Gone; the pass owes its observation alone. Of that file
  `tools/settings-merge.py` reads `[[foreign-hook]]` alone, and neither a prefix nor a `kit` table. Unit 60 §3 names the readers
  outside govkit. Observed by AC11.

### The Migration's claims (L3)

- **S16** — id 5. `policy = 5` is listed as applied without a crash. Held in unit 60 as restated; the pass owes its
  observation alone. Observed by AC12.
- **S17** — id 14. Each "today" claim is a probe result. Held in unit 60 as restated; the pass owes its observation
  alone: each outcome its S15 table and its Migration state was read by running `27ef06cc6e`'s govkit over such a
  target on 2026-12-23. Observed by AC12.

### Criteria that read what they claim (L2, L7, L8)

- **S15** — id 4. Unit 60 AC12 observes S12's claims. Gone as written; the pass owes its observation alone. Unit 52
  AC13 holds as written, and unit 58 AC8 reads by `read_attribution_tokens`. Observed by AC13.
- **S22** — id 16. The ask rows have a floor. Held; the pass owes its observation alone. The ask rows naming the leg
  number the builds whose specs unit 50's waiver rows hold, two on each side. Observed by AC14.
- **S23** — id 17. The count's printed form. Gone; the pass owes its observation alone. Unit 58 AC15 and unit 60 AC15
  read the lines, not a count. Observed by AC15.

### One routed-entries reader (L9)

- **S24** — id 20. No second reader of the routed entries. Gone; the pass owes its observation alone. No probe of units
  58 or 60 parses `ROUTED_PATHS`, by unit 60 §8 F5, and `tools/memory-tree/routed_commits.py#check_conf` stays the
  reader that refuses a bad entry. Observed by AC16.

### The declared write set (L10)

- **S25** — id 24. The write set names each record a pass may write. Gone; the pass owes its observation alone. Unit 60
  S4 writes no record for unit 57, so unit 60's Files touched owes none. Observed by AC17.

## 3. Non-goals (OUT)

- Rewording the spec text of units 48, 57, 58, 59 and 60, or any answer in a ledger.
- A deploy value that names a root install. §8 F3 records why it is refused here.
- The report's left-shift gates (the spec-lints and the checklist entries). No clause of this build
  names them.
- The keys inside a `discharge` table. `decline_findings` reports a missing `command` and one that is no array.
- The planted one-way case itself, which is unit 59's.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-48` — S25's shapes in `target_context` and S26's step route, which S12 reads as landed (id 18)
- **consumes-from** `TOOL-dFurnishedOrders-57` — S1's reading of the checker's lines and §5's empty-reach rule, by which S14 settles a gaining commit (id 28)
- **consumes-from** `TOOL-dFurnishedOrders-58` — S10's ledger-read rule, AC8's attribution probe and the ask rows AC17 reads, which S15, S22 and S24 read (ids 4, 16, 20)
- **consumes-from** `TOOL-dFurnishedOrders-59` — S1, S2, AC1 and AC3, the planted row and what shows the case distinguishes, whose landed functions S7 to S9 and S18 to S20 read (ids 13, 12, 19, 6, 7, 31)
- **consumes-from** `TOOL-dFurnishedOrders-60` — S15's `check_deploy_shapes`, which S13 extends and S12 and S27 read, with S4, S10, S12 to S14, S19, S22, §4, §5, F2, F3 and AC5, AC6, AC9, AC12 to AC15, AC17 and AC20, which S1 to S6, S11, S15 to S17 and S21 to S26 read as that unit restates them (ids 1, 9, 27, 2, 3, 10, 11, 22, 18, 29, 28, 4, 5, 14, 15, 16, 17, 20, 24, 25, 30)

## 4. Design

### Why one unit

The minors land on units 59 and 60. What is left is one extension of unit 60's function, one runbook sentence and one
helper of the matrix. They repair one descriptor's meaning, so one unit holds them. It takes order 33, one above unit
60's, whose function it extends.

### The deploy check, after this unit

```
check_deploy_shapes(deploy, path) : unit 60 S15, then for each row of decline, i from 1:
    kit, dest, why, taken_as, consumed_into : present and no str  -> Refusal "<path>: 'decline[<i>].<field>' ..."   S13
    discharge                               : present and no dict -> the same                                       S13
load_deploy                                 : its one caller                                                        S12
```

### The matrix's two prefixes, after this unit

```
PFX                        : where gov's checkout keeps its kits        -> paths of the host and of a fixture gov
derive_target_prefix(PFX)  : what `apply` reads from the descriptor     -> the five descriptors, paths under a target    S11
```

At gov's own `tools/` the two are the same string, so the matrix's verdict there does not move.

### The landing walk

```
for c in git rev-list --no-merges ec8714d53a..<tip>:                                                  S4
    gained := guard(c) - guard(c^1), "govkit selftest" of tools/gate-legs.json
    gained and the checker's hits at c for another build's spec  -> c adds that many waiver rows, and asks   S14
```

### What it does not check

- That the reach of S14 is complete beyond what the checker prints.
- A row's values: a `dest` that is a string and names nothing is `decline_findings`' to report.
- That a target prefix other than the host's works. The matrix writes the one its own checkout uses.

### Inventory

Minted: `derive_target_prefix` in `tools/govkit/matrix.py`, for which `lexicon.py --suggest` answers OK on
`py.function`. No printed token, flag or file.

### Migration

None for data. A target whose `[[decline]]` row holds a wrong-typed field is refused by every verb that loads it, where
`apply` ran over it before, and the message names the field. No well-formed descriptor is refused.

### Rollout

Live at landing, at order 33, after units 59 and 60. The pass moves no version line; the lander mints what a landing
owes. No path here is on the `watch:` line, so no re-stamp is owed.

### Files touched (estimate)

- `tools/govkit/govkit.py`
- `tools/govkit/selftest.py`
- `tools/govkit/matrix.py`
- `WIRE-INTO-PROJECT.md`
- `memory/map/generated/symbols.json` (regenerated by `python tools/codebase-map/gen_map.py --write`)
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-61-1-acceptance-ledger.md` (its own ledger, dated the day of the pass)

### Alternatives rejected

- **Call `check_deploy_shapes` from `target_context` too (§8 F2).** It would run once per kit over what the load has
  already graded.
- **A root-install value in `deploy.toml` (§8 F3).** It is a new install location, M3 veto 2.
- **Leave the row fields to `decline_findings` (§8 F4).** `apply` never calls it.

## 5. Production-readiness checklist

- security — S13 refuses each wrong-typed `[[decline]]` field at the one load, before a verb writes.
- perf / scale — a few type tests per row, in process. S14 runs the checker only over a commit that gains a row.
- error / empty / loading states — an absent field and an empty `decline` pass.
- observability — each refusal names the descriptor, the row's index and the field.
- risks — a descriptor `apply` ran over before is refused (§4 "Migration").
- testing — AC1 to AC17 by probes and fixtures; the arms of §7 at the close.
- migration — none for data.
- user docs — `WIRE-INTO-PROJECT.md` (S11). No `help/` page names the deploy `prefix` key.

## 6. Acceptance criteria

Two are red at `27ef06cc6e`, AC7 and AC10. AC9 is red until unit 60 lands. Each other criterion observes a held or gone
item and says which.

- **AC1** — When `python tools/check-spec-tokens.py --list --spec <spec>` runs over the spec of `TOOL-aDeclaredBound-4`, a
  `NEAR` line carries `govkit selftest <- tools/drift-audit/drift_signals.py` and says it predates
  `SPEC_GUARD_LEGS_CUTOFF`, and no `HIT` or `WAIVED` line carries it. No row of
  `memory/project/spec-token-waivers.txt` is keyed to it.
  Red when: a `NEAR` token is counted, or a row is keyed to one. It observes S1 to S3.
- **AC2** — When a probe walks S4's range and compares the `govkit selftest` guard of `git show <c>:tools/gate-legs.json`
  with that of the first parent, it names no gaining commit, or for each it names the main loop's checker run and the
  waiver rows and asks that commit adds. In a scratch clone with one commit that adds a row and a `git merge --no-ff` of
  a side branch that adds another, it names the two adding commits and not the merge. Without `--no-merges` it names
  the merge too.
  Red when: a merge is read as a gain, or a row lands without what its reach owes. It observes S4 and S14.
  fixture: a scratch clone under the run's scratch directory.
- **AC3** — When `git diff ec8714d53a <tip> -- tools/run-gates/derive-ceilings.py` runs, it prints nothing that a unit of
  58 to 61 wrote.
  Red when: a parse moves with no comparison over one input. It observes S5 and S6, gone.
- **AC4** — When `python -B -c` imports the suite and hands `derive_guard_misses` the path `tools/roles/` and the landed
  guard with its raw `{prefix}/roles/` row replaced by one for that kit's `kit.toml` under the same token, it answers
  `tools/roles/`. Over the path `tools/roles/kit.toml` and the same list it answers none.
  Red when: the match reads an unresolved spelling, or a row below a home covers it. It observes S7 and S18, held.
- **AC5** — When the first call of AC4 runs with `load_catalog_module` answering a module whose `check_guard_trips` also
  matches with its two arguments swapped, the answer is empty.
  `git grep -n "check_guard_trips(" -- tools/govkit/selftest.py` prints one call.
  Red when: the replaced rule lands on an object the arm never calls. It observes S8, S9, S19 and S20.
- **AC6** — When `python -B -c` reads `inspect.signature` of `check_selftest_guard_inputs`, it has no parameter, and
  `git grep -n "spec-token checker" -- tools/govkit/selftest.py` prints nothing.
  Red when: a root with no registry can reach the arm unnamed. It observes S10, gone.
- **AC7** — When `grep -n "root install" WIRE-INTO-PROJECT.md` runs, the lines under **Definitions** say that
  `deploy.toml` cannot express a root install and that an empty or absent `prefix` there means `tools`. When
  `python -B -c` imports `matrix` from `tools/govkit` and calls `derive_target_prefix("")` and
  `derive_target_prefix("x/")`, they return `tools/` and `x/`. `git grep -n 'PFX\[:-1\]' -- tools/govkit/matrix.py` prints
  nothing.
  Red when: the runbook promises a root install through an empty prefix, or a fixture expects a path govkit does not
  write, as both do at `27ef06cc6e`.
- **AC8** — When `grep -n "selftest.py"` runs over unit 60's spec, no line it prints cites an arm for what an empty
  `prefix` means.
  Red when: a cited arm is quoted for a conclusion it does not assert. It observes S21, gone.
- **AC9** — When `python tools/govkit/steps/retired_dispatch_args.py witness <t> checklist` runs over a target with a
  receipt whose `deploy.toml` holds `gate_runner = 5`, it exits 1 naming the file and the key, with no `Traceback`.
  `git grep -n "check_deploy_shapes(" -- tools/govkit/govkit.py` prints its definition and one call, in `load_deploy`.
  Red when: a reader of a target's descriptor meets a bad shape without the named refusal. It observes S12.
  fixture: a receipt target under the run's scratch directory.
- **AC10** — When `python tools/govkit/govkit.py apply --target <t>` runs over fresh scratch targets whose `deploy.toml`
  holds, one each, a `[[decline]]` row with `dest = ["a"]`, `kit = ["a"]`, `why = 5`, `taken_as = 5`,
  `consumed_into = 5` and `discharge = "x"`, and `check --target <t>` runs over a target installed first, its
  `deploy.toml` then rewritten to hold each of those rows in turn, each run exits 1 or 2 naming `decline[1].<field>`,
  with no `Traceback`, and `apply` leaves no install receipt. `inert = "x"` and
  `decline = "x"` are refused the same way, naming the key. A row whose fields are well formed passes the load.
  Red when: a wrong-typed field reaches a dereference or is applied over, as each is at `27ef06cc6e`, or a string passes
  for an array.
  fixture: fresh scratch targets and one installed, under the run's scratch directory.
- **AC11** — When `git grep -n -e _load_declared_prefix -e 'get("kit")' -- tools/settings-merge.py` runs, it prints
  nothing, and unit 60 §3 names `tools/settings-merge.py` and `tools/playbook/render_playbook.py`.
  Red when: a wrong-typed `kit` can raise in settings-merge. It observes S26, gone.
- **AC12** — When `python tools/govkit/govkit.py` of a scratch clone at `27ef06cc6e` runs `apply` and `plan --coverage`
  over a fresh target for each key of unit 60 S15's table, and `check` over a target installed first, its `deploy.toml`
  then rewritten to hold each key in turn, each outcome is the one that table and unit 60's Migration state,
  `policy = 5` among those `apply` runs over.
  Red when: a "today" claim names a crash the base does not show. It observes S16 and S17, held.
  fixture: a scratch clone, one fresh target per key and one installed, under the run's scratch directory.
- **AC13** — When the ledgers of units 52 and 58 are read under `**Evidences:**`, the AC13 line of the first and the AC8
  line of the second each name `read_attribution_tokens`.
  Red when: the two read attribution by different readers. It observes S15, gone.
- **AC14** — When `grep -n "govkit selftest" memory/builds/dFurnishedOrders/BACKLOG.md` runs, it prints one ask row for
  each build whose spec a `govkit selftest <- ` row `ec8714d53a` added holds, aOrientedCast and aScoutedSeam, and no
  other line.
  Red when: a waiver row's build has no ask row, or an ask row has no waiver row behind it. It observes S22, held.
- **AC15** — When `grep -n "/RECEIPT"` runs over the specs of units 58 and 60, neither states a bare count as what
  `git grep -c` prints.
  Red when: a criterion expects a form the command does not print. It observes S23, gone.
- **AC16** — When `python -B -c` hands `routed_commits.check_conf` a conf whose `ROUTED_PATHS` holds `../x`, it raises a
  refusal naming that entry. `git grep -n "ROUTED_PATHS"` over the specs of units 58 and 60 prints no probe that splits
  it.
  Red when: a probe parses the entries by its own split. It observes S24, gone.
- **AC17** — When the `### Files touched (estimate)` list of unit 60's spec is compared with
  `git show --name-only` of its pass commit, no record of another unit stands in the commit.
  Red when: the declared write set omits a record the pass writes. It observes S25, gone.

## 7. Gates

`govkit selftest` · `govkit selfcheck` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `policy fixtures` · `foreign-prefix parity (every self-test at three prefixes)` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map coverage + freshness` · `codebase-map adopter e2e` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/govkit/selftest.py · covers AC10 · beside unit 60's cases in `check_retired_args_step`, a `[[decline]]` row with each wrong-typed field handed to `load_deploy` in process, each with the `decline[1].<field>` it names, and a well-formed row that passes; staged by taking the field tests out of `check_deploy_shapes`, after deleting `tools/govkit/__pycache__` and running Python with `-B` · none
New arm: tools/govkit/matrix.py · covers AC7 · `derive_target_prefix` over an empty and a set prefix, staged by answering its argument unchanged · none

## 8. Open questions

- **F1 — How many units do the minors take?** Options: (a) one; (b) two, a unit-59 fixture half and a unit-60 half.
  Nothing is left of the first half. RESOLVED (agent, 2026-10-27, delegated): (a), rung 1, BUILD-METHOD M4's one-unit
  rule. widens: none · relaxes: none
- **F2 — Where is `check_deploy_shapes` called (S12)?** Options: (a) from `load_deploy` alone; (b) from `load_deploy` and
  `target_context`. (b) was picked while the upgrade step read through `load_toml`. It reads through `load_deploy` now,
  so (b) reaches no further reader but the matrix, over descriptors it wrote. RESOLVED (agent, 2026-12-23, delegated):
  (a), rung 3, the survivor, as unit 60 §8 F2 builds it. options: (a) > (b) · pick: (a) · admitted-by: principle.p18.
  widens: none · relaxes: none
- **F3 — An empty prefix's documented meaning (S11).** Options: (a) the runbook says `deploy.toml`
  cannot express a root install, and the matrix spells the prefix govkit applies; (b) a non-empty
  root-install value every reader accepts. (b) needs a new install location, which M3 veto 2
  discards. The value `.` is no such value: `apply` does not refuse it by name, writes the kits at the
  repository root with a `./` before each path, then exits 1 because no gate leg's argv matches a
  tracked path, and leaves a receipt behind. So (a)'s sentence holds, since no value gives an install
  that completes. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the first option of the skeptic's
  corrected fix of id 22. widens: none · relaxes: none
- **F4 — The `[[decline]]` row fields (S13).** Options: (a) refuse each present wrong-typed field in
  `check_deploy_shapes`; (b) test the top-level keys alone. (b) leaves rows crashing.
  RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the first branch of the skeptic-judged fix
  of id 29. widens: none · relaxes: none
- **F5 — The source of the routed entries (S24).** No probe reads them now, so nothing is picked over the landed
  `check_conf`. RESOLVED (agent, 2026-12-23, delegated): no reader is built, rung 3, as unit 60 §8 F5 leaves it.
  widens: none · relaxes: none
- **F6 — The sibling reader (S26).** It holds no read of `kit` and no reader of a declared prefix. RESOLVED (agent,
  2026-12-23, delegated): settings-merge is not edited, rung 3, the one that leaves nothing to build. widens: none ·
  relaxes: none
- **F7 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F8 — Where does the landing walk start (S4)?** Options: (a) at `ec8714d53a`, unit 50's commit; (b) at the run's
  pinned base. From (b) the walk meets `60026aef46` and `0a255d782e`, which gained rows and wrote no waiver row before
  the rule stood. Unit 50 then settled the whole guard's reach, so under (b) the walk reds on history no pass can
  change. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor. options: (a) > (b) · pick: (a) ·
  admitted-by: principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the spec audit of the round-8 promotions' minors batched: 13
  MEDIUM and 14 LOW.
- rev-2 · 2026-12-23 · title, §2 to §8, §10 · re-grounded on units 47 to 52 and 57 at `27ef06cc6e` and on units 58 and 60 as restated beside it: S11 and S13 are left, S27 is unit 60's, and every other item reads held or gone; `check_deploy_shapes` has one caller, since the upgrade step reads through `load_deploy`, so F2 is resolved again; the walk of S4 and S14 is owned here and starts at `ec8714d53a`; S7 to S9 and S18 to S20 read the landed match in place of a loaded checker; settings-merge leaves the write set with the reader it lost; no ledger owes an answer; the kit-epoch and settings-merge legs leave the leg line; F8 is new; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.
- rev-3 · 2026-12-24 · §2 S11, §6 AC10 AC12, §8 F3 · folds the deviation records of the built unit: `2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-877` (the `check` half of AC10 and AC12 runs over an installed target, since `check` stops at NOT LANDED before it loads the descriptor of a target with no receipt), `2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-878` (the matrix's `ROOT` is left one directory too high at a root install) and `2026-12-24-build-TOOL-dFurnishedOrders-61-deviation-879` (a prefix of a single dot lands the kits at the root and `apply` exits 1), by the brief 2026-12-24-prompt-TOOL-dFurnishedOrders-61-last-folds.

## 10. Reuse audit

The seams, each read at `27ef06cc6e`:

- `check_deploy_shapes`, which unit 60 S15 adds under `tools/govkit/govkit.py#load_deploy`, for S12, S13 and S27, and
  `#decline_findings` beside it, whose reads give S13 its fields.
- `tools/govkit/upgrade_steps.py#target_context`, whose reading of an empty `prefix` S11 documents, and
  `tools/govkit/matrix.py#derive_install_prefix`, beside which its helper stands.
- `derive_guard_misses` of `tools/govkit/selftest.py` with `derive_trigger` and `check_guard_trips` of
  `tools/run-gates/precommit.py`, for S7 to S9 and S18 to S20.
- The `[guards]` lines `tools/check-spec-tokens.py` prints, for S1 to S3 and S14, and
  `tools/memory-tree/routed_commits.py#check_conf`, for S24.

For the two pieces built no existing seam fits beyond unit 60's function: a search of govkit for a reader that grades a
`[[decline]]` row's types found `decline_findings` alone, which reads the values and is not called by `apply`, and
`target_context` answers the default prefix with no slash and only for a whole descriptor. The recall probe returned
unit 60, this report's M7, TOOL-dPlacedRequest-51 (a first-parent walk split by `--no-merges`) and
DEPL-dCarriedReceipt-5 (the `[[decline]]` rows), none disagreeing with source.

Recall terms used: `python tools/memory-recall/query.py "how does a spec criterion read a checker
population, a commit range and a deploy key shape without passing on an empty or merge-shaped input"
--terms "NEAR guards waiver row first parent merge-base no-merges deploy shape decline prefix root
install frozen fixture"`
