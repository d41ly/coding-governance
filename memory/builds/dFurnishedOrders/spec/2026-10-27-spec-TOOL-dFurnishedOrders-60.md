# TOOL-dFurnishedOrders-60 — the eighth spec audit's 24 minors: the deploy keys no boundary reads yet refused by shape at the one load, and the other 23 observed as units 47 to 57 left them

**Status:** CLOSED · rev-5 · 2026-12-24 · node d · Tier-2 · base dee9e867 · streams tooling · order 32 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-59-round8-fix-return.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-59-round8-fix-return.md) | research | TOOL-dFurnishedOrders-59 |
| [2026-10-27-build-TOOL-dFurnishedOrders-60-deviation-601.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-60-deviation-601.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-60-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-60-1-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-873.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-873.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-874.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-874.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-875.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-875.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-876.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-876.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-934.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-934.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-935.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-935.md) | deviation | — |
| [2026-10-27-prompt-TOOL-dFurnishedOrders-59-round8-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dFurnishedOrders-59-round8-fix-brief.md) | research | TOOL-dFurnishedOrders-59 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-61 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.md) | research | TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-61 |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-60-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-60-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-60-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-60-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-60-last-folds.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-60-last-folds.md) | research | — |
| [2026-10-27-review-TOOL-dFurnishedOrders-59-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-59-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-59 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-7 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md`)
confirmed 11 MEDIUM and 13 LOW findings by raw id, beside its one HIGH, which takes
`TOOL-dFurnishedOrders-59`. BUILD-METHOD M4 batches the minors into one unit (§8 F1). A finding the
report merged into an item still takes its own scope item, at the severity its item gives it
(`review-shape` line: medium 11, low 13).

| Report item | Report id | Severity | Lands on | Scope item |
|---|---|---|---|---|
| M4 | 7 | MEDIUM | unit 54 AC2 | S1 |
| M6 | 10 | MEDIUM | unit 54 S3, AC3 | S2 |
| M7 | 26 | MEDIUM | unit 54 S3, §5, AC3 | S3 |
| M5 | 8 | MEDIUM | unit 57 S4, §6 | S4 |
| L5 | 11 | LOW | unit 57 §4, S1 | S5 |
| L5 | 17 | LOW | unit 57 §4, S1 | S6 |
| L6 | 12 | LOW | unit 57 AC1 | S7 |
| L7 | 13 | LOW | unit 57 title, S1 | S8 |
| M8 | 23 | MEDIUM | unit 57 §5; unit 58 S17 | S9 |
| M1 | 1 | MEDIUM | unit 58 AC19, S25 | S10 |
| M3 | 4 | MEDIUM | unit 58 S3, §4; unit 51 S5 | S11 |
| M2 | 5 | MEDIUM | unit 58 S15, AC8; unit 52 S24, AC13 | S12 |
| M2 | 16 | MEDIUM | unit 58 S15, §10 | S13 |
| M9 | 24 | MEDIUM | unit 58 S18, §4 Migration | S14 |
| M10 | 27 | MEDIUM | unit 58 title, S18, §5, AC14 | S15 |
| L1 | 2 | LOW | unit 58 S20, AC15 | S16 |
| L2 | 3 | LOW | unit 58 S1, §4, §5; unit 52 S13 | S17 |
| L3 | 6 | LOW | unit 58 AC10, AC12, AC20 | S18 |
| L4 | 9 | LOW | unit 58 S23, AC17 | S19 |
| L8 | 14 | LOW | unit 58 AC12 | S20 |
| L9 | 15 | LOW | unit 58 S14, AC11 | S21 |
| L10 | 18 | LOW | unit 58 S8, §4, §10; unit 52 S13, AC4 | S22 |
| L11 | 21 | LOW | unit 58 S17, §5 | S23 |
| L12 | 28 | LOW | unit 58 AC13 | S24 |

The report's skeptics re-graded ids 2, 3, 11, 17 and 21 from medium to low. Each stays at the grade
its item carries, as the raw-id tally does.

## 2. Scope (IN)
Each item is read against `27ef06cc6e`, where units 41 to 52 and 57 are landed. "Held" means the item stands
there; "Gone" means the fault it names is no longer there. Either way the pass owes the item's observation alone.
"Left" names what is still to build. S15 is the one item left. No landed criterion of units 51, 52 or 57 reads false
there, so no ledger owes an AMENDED answer.

### The guard arm's population and failures (M4, M6, M7)

The arm is `check_selftest_guard_inputs` of `tools/govkit/selftest.py`. It reads the set of `derive_apply_inputs`
through `derive_guard_misses`, and loads no spec-token checker, by unit 52 §8 F5.

- **S1** — id 7. The untracked path is graded, and the criterion sees it. Held; the pass owes its observation alone.
  `derive_guard_misses` passes over a path only where gov's tree holds nothing at it, and never asks whether it is
  tracked. So an entry whose descriptor is an untracked file adds one path to the set, and the arm names it while no
  guard row covers it. The coverage is read from the misses, with no map from path to row. Observed by AC1.
- **S2** — id 10. The checker is the arm's first read. Gone; the pass owes its observation alone: with no checker
  loaded, no order of reads is left to state. Observed by AC2.
- **S3** — id 26. Any failure of the loaded checker is named. Gone; the pass owes its observation alone. The match the
  arm loads is the one the runner itself uses, `tools/run-gates/precommit.py`, beside the suite in every tree that
  holds the leg. Observed by AC3.

### Unit 57's reach and records (M5, L5, L6, L7, M8)

- **S4** — id 8. The rise is observed. Held; the pass owes its observation alone. The rows unit 50 added to
  `memory/project/spec-token-waivers.txt` are recorded by that unit's `-deviation-862.md` and `-widen-63.md`. The
  record this item named, `-57-deviation-571.md`, is unit 57's roster promotion and holds no count. Observed by AC4.
- **S5** — id 11. The reach takes the line as printed. Held; the pass owes its observation alone: unit 57 S1 reads the
  tokens the checker's `[guards]` lines print, and types no spacing. Observed by AC5.
- **S6** — id 17. The reach is split on the checker's own separators. Gone; the pass owes its observation alone. Unit
  57 builds no reader, so nothing splits a line. Observed by AC5.
- **S7** — id 12. The equality of tokens and rows can fail. Held; the pass owes its observation alone. Unit 57 AC1 and
  AC2 read it from the checker's plain run, where a row no line prints is stale and a line no row covers is a hit.
  Observed by AC6.
- **S8** — id 13. The reach is the joined guard. Held; the pass owes its observation alone. Unit 57's §1 says the
  checker leaves out the rows broad enough for its broad set. Its title still says "the whole resolved guard", and no
  criterion reads that phrase. Observed by AC7.
- **S9** — id 23. A waiver row names what it waives. Held in the form unit 57 gave it; the pass owes its observation
  alone. The reason column holds the name of the widen record and no prose, by unit 57's deviation 863, and asks
  `TOOL-dFurnishedOrders-68` and `TOOL-dFurnishedOrders-69` name each spec the rows waive. Observed by AC8.

### Guard rows and their reach (M1)

- **S10** — id 1. The landing rule is read from the rows. Gone here; the pass owes its observation alone. Unit 58
  lands no guard row, and unit 61 S4 and S14 own the walk that reads each commit's rows. Observed by AC9.

### The interrupt probe (M3, L2)

- **S11** — id 4. The cleanup ends the child it holds. Held; the pass owes its observation alone. The case `interrupt`
  of arm 75 ends its child by `kill()` on the handle it holds on every branch, and no kill names a pid number of its own.
  Observed by AC10.
- **S17** — id 3. Both branches of the first wait. Gone; the pass owes its observation alone. The first wait has no
  fixed 2 s: it ends when the pid file appears, reads `poll()` once and raises. So a sound run pays no wait, and `S`
  of the roles row owes nothing for it. Observed by AC11.

### One pass predicate (M2)

- **S12** — id 5. S15 names its reader. Held; the pass owes its observation alone. Unit 52 AC13 reads attribution by
  `read_attribution_tokens` and asks separately which commits write outside `memory/`, so the missing path test of
  that reader changes no answer. Its ledger answers AC13 as written. Observed by AC12.
- **S13** — id 16. One predicate, two callers. Gone; the pass owes its observation alone. The attribution rule is
  already one function, `tools/memory-tree/commit_trailers.py#derive_attribution`, which `read_first_passes` of
  `tools/memory-tree/deviation_join.py` and `read_attribution_tokens` both call. The routed-path test stands once in
  the first, and that function has one caller. No second caller is left for a lifted `derive_pass_units` (§8 F5).
  Observed by AC12.

### The deploy descriptor (M9, M10)

- **S14** — id 24. An empty `prefix` stays the default. Held; the pass owes its observation alone.
  `tools/govkit/upgrade_steps.py#target_context` reads `prefix = ""` as `tools`, and refuses a `prefix` and a
  `kit.<eid>.prefix` that is no string. Observed by AC13.
- **S15** — id 27. Every key the engine reads is refused by its shape. Left: five top-level keys are read with no
  shape test. `tools/govkit/upgrade_steps.py#target_context` refuses `prefix`, `kit`, `kit.<eid>` and `answers`,
  `_check_kits_shape` refuses `kits`, and `resolve_owned_rows` refuses `own`; each stays where it is (§8 F2). The pass
  adds `check_deploy_shapes(deploy, path)` to `tools/govkit/govkit.py`, called by `load_deploy` over what it read and
  nowhere else. It raises a `Refusal` naming the descriptor and the key where one of these is present with another
  shape:

  | key | shape | at `27ef06cc6e`, holding `5` |
  |---|---|---|
  | `gate_runner` | table | `apply` ends in a `Traceback` |
  | `policy` | table | read by nothing on a green target |
  | `charter` | table | `check` ends in a `Traceback` |
  | `inert` | array | `apply` ends in a `Traceback` |
  | `decline` | array of tables | `check` and `plan --coverage` end in a `Traceback` |

  A table is a `dict` and an array a `list`, never whatever iterates, so `inert = "x"` and `decline = "x"` are refused
  too (unit 61 S27). A row of `decline` that is no table is named `decline[<i>]`, `<i>` counted from 1. The fields of a
  row are unit 61 S13's, which extends this function. The population is every key read by `deploy.get(` in
  `tools/govkit/govkit.py` and `tools/govkit/upgrade_steps.py`. Observed by AC14.

### Criteria that read what they claim (L1, L3, L4, L8, L9, L12)

- **S16** — id 2. The fixture never spells the needle. Gone; the pass owes its observation alone. Unit 52 AC12 counts a
  line of the helper's own case as the helper's, so its fixture may hold `/RECEIPT]`. Observed by AC15.
- **S18** — id 6. Unit 58's ledger reads take a wrapped token. Held; the pass owes its observation alone: each bullet
  under `**Evidences:**` in the ledgers those criteria name is one physical line. Observed by AC16.
- **S19** — id 9. AC17 bounds what else prints. Held; the pass owes its observation alone. No SEV or KEEP row names
  the leg, and the lines that do are the two asks'. Unit 58 AC17 says so. Observed by AC17.
- **S20** — id 14. AC12's absence half is seen red. Held once observed; the pass owes that observation alone: unit 58
  AC12's search prints a planted call over a scratch copy and nothing over the tree. Observed by AC18.
- **S21** — id 15. The pathspec takes the ledger's name. Gone; the pass owes its observation alone. No criterion reads
  a ledger by a pathspec, and the tree holds one acceptance ledger for unit 46. Observed by AC19.
- **S24** — id 28. AC13 matches the tripped line. Gone with the row, by unit 58 S17; the pass owes its observation
  alone. `--legs-for` prints no line that opens with that leg for the checker. Observed by AC22.

### One parse of a `.leg` row, and the leg's price (L10, L11)

- **S22** — id 18. One parse of a `.leg` row. Gone; the pass owes its observation alone. No program reads `R`: a person
  takes it from the rows the roles note's command prints, by the rule unit 58 S8 adds. So no second parser is built
  and `tools/run-gates/derive-ceilings.py` does not move. Observed by AC20.
- **S23** — id 21. The leg's selection cost is priced. Gone with the row, by unit 58 §8 F2; the pass owes its
  observation alone: no guard is widened, so no selection is added. Observed by AC21.

## 3. Non-goals (OUT)

- The HIGH of the same report: `TOOL-dFurnishedOrders-59` (id 19).
- Rewording the spec text of units 51, 52, 54, 57 and 58, or any answer in their ledgers.
- The report's left-shift gates (the spec-lints, the checklist entries and the policy checks). No
  clause of this build names them.
- Moving the refusals of units 45, 48 and 52 out of `target_context` (§8 F2).
- The fields of a `[[decline]]` row, which unit 61 S13 adds, and the values inside `[gate_runner]`, which
  `validate_gate_runner` of `tools/govkit/govkit.py` reports.
- The readers of `.governance/deploy.toml` outside govkit. `tools/playbook/render_playbook.py` and
  `tools/settings-merge.py` each test the keys they read.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-51` — the interrupt case's cleanup by the held handle, which S11 reads (id 4)
- **consumes-from** `TOOL-dFurnishedOrders-52` — S13's `R`, S24's route and AC4 and AC13, which S12, S17 and S22 read as landed (ids 5, 3, 18)
- **consumes-from** `TOOL-dFurnishedOrders-54` — S3 and AC2 and AC3, a match that loads no checker and an untracked path that is graded, which S1 to S3 read (ids 7, 10, 26)
- **consumes-from** `TOOL-dFurnishedOrders-56` — S1 as settled, the named misses in place of a returned dict, which S1 reads for the `scratch-kit` path (id 7)
- **consumes-from** `TOOL-dFurnishedOrders-57` — S1, S4 and AC1 to AC3, the reach read from the checker's lines and its records, which S4 to S9 read (ids 8, 11, 17, 12, 13, 23)
- **consumes-from** `TOOL-dFurnishedOrders-58` — S1, S3, S8, S14, S15, S17, S18, S20 and AC10 to AC20, which S10 to S24 read as that unit restates them (ids 23, 1, 4, 5, 16, 24, 27, 2, 3, 6, 9, 14, 15, 18, 21, 28)
- **hands-off** `TOOL-dFurnishedOrders-61` — S2, S7, S10, S12 to S15, S19, §4, §5, F2, F3 and AC2, AC5, AC6, AC9, AC12 to AC15, AC17 and AC20, which unit 61 S1 to S6, S10 to S17 and S21 to S27 settle (ids 1, 9, 27, 2, 3, 10, 11, 22, 18, 29, 28, 4, 5, 14, 15, 16, 17, 20, 24, 25 and 30 of the ninth audit)

## 4. Design

### Why one unit

The minors land on units 51, 52, 54, 57 and 58. What is left is one function and its call in `tools/govkit/govkit.py`,
with its cases, so there is no second half to split off.

### The deploy load, after this unit

```
load_deploy(target)               : d := load_toml(p); check_deploy_shapes(d, p); return d          S15
check_deploy_shapes(deploy, path) :
    gate_runner, policy, charter  : present and no dict  -> Refusal "<path>: '<key>' is not a table ..."
    inert, decline                : present and no list  -> Refusal "<path>: '<key>' is not an array ..."
    decline, each row from 1      : no dict              -> Refusal "<path>: 'decline[<i>]' is not a table ..."
target_context, _check_kits_shape, resolve_owned_rows : unchanged, each refusing the keys it reads
```

Each verb that takes a target reads its descriptor through `load_deploy`, and so does the step
`tools/govkit/steps/retired_dispatch_args.py`. So the refusal comes before a verb writes anything.

### What it does not check

- A key that no `deploy.get(` of the two modules reads, and a key inside `policy`, `charter` or `gate_runner`.
- A descriptor read by another kit, which grades its own keys.
- `prefix`, `kit`, `answers`, `kits` and `own`. Each keeps the refusal it has, raised where the verb first reads it.

### Inventory

Minted: `check_deploy_shapes` in `tools/govkit/govkit.py`, for which `lexicon.py --suggest` answers OK on
`py.function`. No printed token, flag or file.

### Migration

None for data. A target whose descriptor holds one of S15's shapes is refused by every verb that loads it, where at
`27ef06cc6e` `apply` ran over `policy = 5`, `charter = 5`, `inert = "x"` and a malformed `decline`. The message names
the key, and correcting it restores the run. gov's own `.governance/deploy.toml` holds a table under `charter` and
none of the other four keys.

### Rollout

Live at landing, at order 32, after every unit it lands on. The pass moves no version line; the lander mints what a
landing owes. No path here is on the `watch:` line, so no re-stamp is owed.

### Files touched (estimate)

- `tools/govkit/govkit.py`
- `tools/govkit/selftest.py`
- `memory/map/generated/symbols.json` (regenerated by `python tools/codebase-map/gen_map.py --write`)
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-60-1-acceptance-ledger.md` (its own ledger, dated the day of the pass)

### Alternatives rejected

- **Refuse `prefix = ""` (S14).** It removes a default every reader and one arm agree on.
- **Test each key where it is read (S15).** `plan`, `check` and `update` read `decline`, and `apply` writes without
  reading it.

## 5. Production-readiness checklist

- security — S15 refuses five wrong-typed keys at the one load, before a verb writes. S14 keeps an empty prefix safe.
- perf / scale — a few type tests per load, in process.
- error / empty / loading states — an absent key passes, and each key's empty table or array passes.
- observability — each refusal names the descriptor and the key, and a row its index.
- risks — a descriptor `apply` ran over before is refused (§4 "Migration").
- testing — AC1 to AC22 by probes and fixtures; the arm of §7 at the close.
- migration — none for data.
- user docs — none: a refusal message that says what to write. No page under `help/` lists the descriptor's shapes.

## 6. Acceptance criteria

One is red at `27ef06cc6e`, AC14. Each other criterion observes a held or gone item and says which.

- **AC1** — When `python -B -c` imports the suite in a scratch clone and hands `derive_apply_inputs` the registry with
  one more entry, id `scratch-kit`, whose descriptor is an untracked file of the clone, the set holds one path more
  than without it. `derive_guard_misses` over that set and the landed guard names that path alone, and with a row for
  it added to a copy of the guard it names none.
  Red when: an arm that passes over untracked paths reads green. It observes S1, held.
  fixture: a scratch clone and a `kit.toml` written there, under the run's scratch directory.
- **AC2** — When `git grep -n "check-spec-tokens" -- tools/govkit/selftest.py` runs, it prints one line, the one that
  names `late`, a registry entry's descriptor.
  Red when: the arm reads the checker, in whatever order. It observes S2, gone.
- **AC3** — When `git grep -n "spec-token checker" -- tools/govkit/selftest.py` runs, it prints nothing, and
  `derive_guard_misses` holds one module load, of run-gates' `precommit.py`.
  Red when: an arm loads a module whose failure nothing names. It observes S3, gone.
- **AC4** — When `2026-12-23-build-TOOL-dFurnishedOrders-50-deviation-862.md` is read, it carries `**Bound:**`,
  `**Tier:**`, `**Reason:**` and `**Surface:**`, and `2026-12-23-build-TOOL-dFurnishedOrders-50-widen-63.md` lists each
  `govkit selftest <- ` key `ec8714d53a` added to the waiver file.
  Red when: the shrink-only count rises with no record. It observes S4, held.
- **AC5** — When `python tools/check-spec-tokens.py --list --spec <spec>` runs in a scratch clone over the spec ask
  `TOOL-dFurnishedOrders-68` names, a `WAIVED` `[guards]` line carries
  `govkit selftest <- tools/workflows/unattended-build.template.js`. With that waiver row taken out of the clone's
  file, a `HIT` line carries the same token.
  Red when: the reach loses an unwaived hit. It observes S5 and S6.
  fixture: a scratch clone under the run's scratch directory.
- **AC6** — When unit 57's AC1 and AC2 are read with the main loop's runs of the checker beside them, the
  `govkit selftest <- ` tokens printed equal the rows with that prefix, a row taken out is printed as a hit, and a row
  re-keyed is printed as stale.
  Red when: a mis-keyed or missing row reads green. It observes S7, held.
  permission: the runs are the main loop's, since the whole-tree checker is a leg's argv.
- **AC7** — When `python tools/check-spec-tokens.py --list --spec <spec>` runs over a spec whose Files touched names
  `tools/memory-tree/HYGIENE.template.md`, that of `TOOL-dPinnedHandoff-1`, a `NEAR` line says the path
  matches only broad guards, and no `govkit selftest <- ` token carries it.
  Red when: a path only a broad row covers is read as reached. It observes S8, held.
- **AC8** — When the reason column of each `govkit selftest <- ` row `ec8714d53a` added is read, it is
  `widened:2026-12-23-build-TOOL-dFurnishedOrders-50-widen-63`. For each spec asks `TOOL-dFurnishedOrders-68` and
  `TOOL-dFurnishedOrders-69` name, the command of AC5 prints a `WAIVED` line under the token its ask gives it:
  `TOOL-aScoutedSeam-1` under `spawn-guard self-test`, by `reuse-scout.js`, and each other spec
  under one of those `govkit selftest <- ` tokens.
  Red when: a row waives a spec no ask names, or a reason holds prose. It observes S9, held.
- **AC9** — When unit 61 AC2's walk, which reads `git show <c>:tools/gate-legs.json`, runs over this unit's own pass commit,
  it finds no guard row gained.
  Red when: a guard row lands in a commit without its reach's rows. It observes S10, gone.
- **AC10** — When the body of arm 75's case `interrupt` is cut from its suite and run by `python -B` over the roles
  kit's `roles_lib.py` with the stub that writes a reaped process's pid, the case fails by that name and the handle it holds
  answers `poll()` with an exit code. `git grep -n "os\.kill" -- tools/roles/adopt-roles.test.sh` prints nothing.
  Red when: a live stub outlives the run, or a pid no handle holds is killed. It observes S11, held.
  fixture: stub `.py` files and a pid file under the run's scratch directory.
- **AC11** — When that body runs with the suite's own stub and the time of the raise is recorded, `KeyboardInterrupt`
  comes at the first poll after the pid file appears, with no fixed wait between. The roles row's note counts no wait of the case.
  Red when: a fixed wait is paid on a sound run and priced nowhere. It observes S17, gone.
- **AC12** — When `python -B -c` hands `read_first_passes` a trailerless commit that names two units and writes only
  under `memory/`, it answers none. The same commit writing a routed path answers both, and a commit with a `Pass:`
  trailer answers the trailer's id alone. Of two passes it answers the older.
  `git grep -c "test_routed_path" -- tools/memory-tree/deviation_join.py` counts one line.
  Red when: a memory-only commit is attributed, or a second routed-path test appears. It observes S12 and S13.
  fixture: commits in memory, passed as arguments.
- **AC13** — When `python tools/govkit/govkit.py apply --target <t>` runs over a scratch target whose `deploy.toml` holds
  `prefix = ""`, it exits 0 and the kit lands under `tools/`. With `[kit.check-wiring]` holding `prefix = 5` it exits 2
  naming `kit.check-wiring.prefix`, with no `Traceback`.
  Red when: an empty prefix is refused, or a non-string per-kit prefix is read. It observes S14, held.
  fixture: two scratch targets, `kits = ["check-wiring"]`, under the run's scratch directory.
- **AC14** — When the same command runs over fresh scratch targets whose `deploy.toml` holds, one each,
  `gate_runner = 5`, `policy = 5`, `charter = 5`, `inert = 5`, `decline = 5` and `decline = [5]`, and
  `check --target <t>` runs over a target installed first, its `deploy.toml` then rewritten to hold each of those
  values in turn, each run exits 1 or 2 naming the file and the key, the last as `decline[1]`, with no `Traceback`,
  and `apply` leaves no install receipt.
  gov's own descriptor passes. `grep -ohE 'deploy\.get\("[a-z_]+"'` over the two modules S15 names prints no key outside
  its table and the six keys refused elsewhere.
  Red when: a wrong-typed key reaches a dereference, or is applied over, as each of the six is at `27ef06cc6e`.
  fixture: six fresh scratch targets and one installed, under the run's scratch directory.
- **AC15** — When `git grep -n -F '/RECEIPT]' -- tools/govkit/selftest.py` runs, every line it prints stands in
  `read_receipt_lines` or its own case.
  Red when: an arm keeps a needle of its own. It observes S16, gone, as unit 58 AC15 does.
- **AC16** — When `grep -n` reads the ledgers of units 48, 50 and 52 under `**Evidences:**`, every line opens `- `.
  Red when: a wrapped token reads as an unanswered row. It observes S18, held.
- **AC17** — When `grep -n -E "^- (SEV|KEEP) · .*govkit selftest" memory/builds/dFurnishedOrders/BACKLOG.md` runs, it
  prints nothing, and every line `grep -n "govkit selftest"` prints over that file opens
  `<n>:- TOOL-dFurnishedOrders-`.
  Red when: a disposition row names the leg. It observes S19, held.
- **AC18** — When unit 58 AC12's search runs over a scratch copy of the suite with a `read_legs_for(` call planted in
  `check_selftest_guard_inputs`, it prints that line. Over the tree it prints nothing, while
  `git grep -n "check_guard_trips(" -- tools/govkit/selftest.py` prints the arm's match.
  Red when: the absence check is never seen red. It observes S20.
  fixture: a scratch copy of the suite.
- **AC19** — When `git ls-files 'memory/builds/dFurnishedOrders/build/*-build-TOOL-dFurnishedOrders-46-*ledger.md'` runs, it
  prints one path, unit 46's acceptance ledger.
  Red when: another ledger kind is read as the acceptance ledger. It observes S21, gone.
- **AC20** — When `git grep -n "read_leg_row"` runs over `tools/`, the readers it prints are `read_leg_row` of
  `tools/run-gates/attr_cache.py`, `read_leg_row22` of the govkit suite and `_read_leg_rows` of
  `tools/playbook/tag_index.py`, each already there at `5a2644f0e3`, this build's base, and no other. This unit's pass
  commit does not name `tools/run-gates/derive-ceilings.py`.
  Red when: a parser with no caller is added. It observes S22, gone.
- **AC21** — When `git diff <base> -- tools/gate-legs.json tools/govkit/registry.toml` runs over this unit's pass, it
  prints nothing.
  Red when: the leg's widening ships unpriced. It observes S23, gone.
- **AC22** — When `python tools/check-spec-tokens.py --legs-for tools/check-spec-tokens.py` runs, no line, after its
  two-space indent, starts `govkit selftest <- tools/check-spec-tokens.py [`.
  Red when: the leg is selected by a file no arm loads. It observes S24, gone.

## 7. Gates

`govkit selftest` · `govkit selfcheck` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `policy fixtures` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map coverage + freshness` · `codebase-map adopter e2e` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/govkit/selftest.py · covers AC14 · in `check_retired_args_step`, beside the deploy values unit 48 AC12 plants, S15's shapes handed to `load_deploy` in process, each with the key it names, and one well-formed descriptor of all five keys that passes; staged by taking the call out of `load_deploy`, after deleting `tools/govkit/__pycache__` and running Python with `-B` · none

## 8. Open questions

- **F1 — How many units do the minors take?** Options: (a) one; (b) two, a `tools/govkit/` half and a records, roles
  and run-gates half. Nothing is left of the second half. RESOLVED (agent, 2026-10-27, delegated): (a), rung 1,
  BUILD-METHOD M4's one-unit rule. widens: none · relaxes: none
- **F2 — Where does the deploy shape check live (S15)?** Options: (a) one check called by `load_deploy` for the keys no
  boundary refuses, the refusals of `target_context` staying; (b) one check holding every shape, those of units 45, 48
  and 52 moved into it; (c) a test at each read. (b) moves refusals that also grade a `prefix` read from a receipt and
  an answer the entry's own descriptor names, neither of which the load can see. (c) leaves
  `apply` running over a `charter` and a `decline` it never reads. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor that yields to unit 52 §8
  F9. options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F3 — An empty `prefix` (S14): keep the default or refuse it?** Options: (a) refuse only a non-string, keeping `""` as
  `tools`; (b) refuse `""` at every reader. (b) changes a default every reader agrees on. RESOLVED (agent, 2026-10-27,
  delegated): (a), rung 3, the first option of the skeptic-judged fix of id 24. widens: none · relaxes: none
- **F4 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F5 — Is one shared pass predicate lifted out of `read_first_passes` (S13)?** Options: (a) no; (b) lift the
  per-commit rule as `derive_pass_units`. Its shared half is `derive_attribution`, landed. The routed-path half has one
  caller, and the second one the finding named, unit 58's probe, now reads by `read_attribution_tokens`. (b) mints a
  function for one caller. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor. options: (a) > (b) ·
  pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the spec audit of the round-7 promotions' minors batched: 11
  MEDIUM and 13 LOW.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-61, promoted from the spec audit of the round-8 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-59-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-12-23 · title, §1 to §8, §10 · re-grounded on units 47 to 52 and 57 at `27ef06cc6e`: S15 is the one item left and every other reads held or gone; `check_deploy_shapes` is called by `load_deploy` alone for the five keys no boundary refuses, so F2 is resolved again; no `derive_pass_units` and no `read_leg_row` is built, and the roles suite, `deviation_join.py`, `derive-ceilings.py`, the budgets and the waivers leave the write set; S4 names unit 50's records; S9 reads the widen record's name; S10's walk is unit 61's; no ledger owes an answer; the kit-epoch leg leaves the leg line; F5 is new; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.
- rev-4 · 2026-12-24 · §6 AC8 AC14 · folds the deviation records of the built unit: `2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-873` (AC14's `check` half runs over an installed target, since `check` stops at NOT LANDED before it loads the descriptor of a target with no receipt) and `2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-875` (AC8 reads each spec under the token its ask gives it), by the brief 2026-12-24-prompt-TOOL-dFurnishedOrders-60-last-folds.
- rev-5 · 2026-12-24 · §6 AC20 · folds the deviation record of the built unit `2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-876` (the search prints three readers older than this build's base, and no parser was built), which corrects `2026-12-24-build-TOOL-dFurnishedOrders-60-deviation-874`, folded nowhere; by the brief 2026-12-24-prompt-TOOL-dFurnishedOrders-61-last-folds.

## 10. Reuse audit

The seams, each read at `27ef06cc6e`:

- `tools/govkit/govkit.py#load_deploy`, the one load every verb and the retired-argument step read a target's
  descriptor through, for S15. `_check_kits_shape` in `resolve_selection`, `resolve_owned_rows` and
  `tools/govkit/upgrade_steps.py#target_context` are the precedents for a refusal that names the key.
- `check_selftest_guard_inputs`, `derive_apply_inputs` and `derive_guard_misses` of `tools/govkit/selftest.py`, for S1
  to S3.
- `tools/memory-tree/commit_trailers.py#derive_attribution` and `tools/memory-tree/deviation_join.py#read_first_passes`,
  for S12 and S13.
- The `[guards]` lines `tools/check-spec-tokens.py` prints under `--list --spec` and `--legs-for`, for S5 to S9 and S24.

For a shape test over the whole descriptor no existing seam fits: a search of the deployer for a function that grades
the loaded descriptor found the three refusals above, each over the keys its caller reads. The recall probe returned
TOOL-dDeclaredLoop-23's reuse scout, this report's M2, the round-6 report's note on unit 52 S24, unit 58 S15 and
TOOL-aWindowedPass-2, none disagreeing with source.

Recall terms used: `python tools/memory-recall/query.py "how is a commit attributed to a unit pass by
trailer subject token and routed path, and how is a deploy table refused by shape" --terms "pass
trailer subject token ROUTED_PATHS read_first_passes test_routed_path load_deploy shape refusal waiver
row"`
