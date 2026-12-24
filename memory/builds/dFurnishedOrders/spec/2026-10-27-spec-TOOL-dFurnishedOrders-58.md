# TOOL-dFurnishedOrders-58 — the seventh spec audit's 27 minors: the interrupt stub started on the base interpreter, a roles reading that counts only the rows that passed, and the other 25 observed as units 47 to 57 left them

**Status:** CLOSED · rev-6 · 2026-12-24 · node d · Tier-2 · base 5647189e · streams tooling · order 31 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-58-deviation-581.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-58-deviation-581.md) | deviation | — |
| [2026-10-27-build-TOOL-dFurnishedOrders-58-deviation-582.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-58-deviation-582.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-build-TOOL-dFurnishedOrders-58-deviation-583.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-58-deviation-583.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-58-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-58-1-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-58-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-58-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-58-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-58-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.md) | research | TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-6 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-50-spec-audit-round1.md`)
confirmed 17 MEDIUM and 10 LOW findings by raw id, beside its BLOCKER and four HIGHs, which take
`TOOL-dFurnishedOrders-53` to `TOOL-dFurnishedOrders-57`. BUILD-METHOD M4 batches the minors into one
unit (§8 F1). A finding the report merged into an item still takes its own scope item, at the
severity its raw-id tally gives it (`review-shape` line: medium 17, low 10).

| Report item | Report id | Severity | Lands on | Scope item |
|---|---|---|---|---|
| M1 | 1 | MEDIUM | unit 51 S1, S3, AC2 | S1 |
| M1 | 30 | MEDIUM | unit 51 §4, AC2 | S2 |
| M2 | 2 | MEDIUM | unit 51 S2, S5, §5 | S3 |
| M13 | 29 | MEDIUM | unit 51 S1, §4 | S4 |
| L7 | 33 | LOW | unit 51 S2, S5, AC2; unit 52 S15, AC5 | S5 |
| M7 | 9 | MEDIUM | unit 52 §7 | S6 |
| M6 | 8 | MEDIUM | unit 52 AC1 | S7 |
| L6 | 32 | LOW | unit 52 S12, S13, AC4 | S8 |
| M4 | 6 | MEDIUM | unit 52 AC13 | S9 |
| M4 | 13 | MEDIUM | unit 52 AC11 | S10 |
| M5 | 7 | MEDIUM | unit 52 AC15 | S11 |
| L3 | 15 | LOW | unit 52 S26, AC15 | S12 |
| L3 | 34 | LOW | unit 52 S26, AC15 | S13 |
| M12 | 27 | MEDIUM | unit 52 S19, AC9 | S14 |
| L5 | 20 | LOW | unit 52 S24, AC13 | S15 |
| M8 | 12 | MEDIUM | unit 52 S16, AC6 | S16 |
| M11 | 24 | MEDIUM | unit 52 S16, §7 | S17 |
| M14 | 31 | MEDIUM | unit 52 S18, AC8 | S18 |
| L2 | 10 | LOW | unit 52 S22 | S19 |
| L2 | 21 | LOW | unit 52 AC12 | S20 |
| L4 | 17 | LOW | unit 52 S9 | S21 |
| M3 | 4 | MEDIUM | unit 50 AC4 | S22 |
| M3 | 28 | MEDIUM | unit 50 S5, AC4 | S23 |
| M9 | 19 | MEDIUM | unit 50 S2, S3, AC2, AC3 | S24 |
| M10 | 22 | MEDIUM | unit 50 Rollout, S5 | S25 |
| L1 | 5 | LOW | unit 50 Inventory | S26 |
| L1 | 26 | LOW | unit 50 Files touched | S27 |

The report's synthesizer read id 12 as high and ids 15 and 34 as medium. Each stays at the grade its
raw id carries, as the tally does.

## 2. Scope (IN)
Each item is read against `27ef06cc6e`, where units 41 to 52 and 57 are landed. "Held" means the item stands
there; "Gone" means the fault it names is no longer there. Either way the pass owes the item's observation alone.
"Left" names what is still to build. No landed criterion of units 48 to 52 or 57 reads false there, so no ledger
owes an AMENDED answer.

### The interrupt probe (M1, M2, M13, L7)

These land on the case `interrupt` of arm 75 in `tools/roles/adopt-roles.test.sh`. It holds the child `run_bounded`
of the roles kit started, in `held`, and reads whether it lives by that handle's `poll()`.

- **S1** — id 1. The not-live branch has a fixture. Held; the pass owes its observation alone: unit 51 AC2's third
  stub exits while its helper writes the stub's own pid, so it passes the pid check and stops at the not-live one.
  Observed by AC1.
- **S2** — id 30. One line per branch. Held; the pass owes its observation alone: a pid that is not the child's
  prints `DEAD PROBE: stub pid is not the child's pid`, and an ended child prints `DEAD PROBE: stub pid <n> not
  live before the interrupt`, `<n>` the `Popen` pid. Observed by AC1.
- **S3** — id 2. A reused pid is never killed. Gone; the pass owes its observation alone. The case ends the child
  by `kill()` on the handle it holds and names no pid number to a kill, so there is no creation time to keep.
  Observed by AC2.
- **S4** — id 29. The stub runs on the base interpreter. Left, whole: the case hands `run_bounded` plain
  `sys.executable`. Under a venv whose `python.exe` is a redirector, `Popen` holds the redirector and the stub
  writes the pid of the interpreter it started, so a sound kit fails there as `DEAD PROBE: stub pid is not the
  child's pid`. The pass starts the stub with `getattr(sys, "_base_executable", None) or sys.executable`, the rule
  `JOB_CHILD_PROGRAM` of `tools/run-gates/measure_legs.py` states. The case's other children keep `sys.executable`,
  since no pid of theirs is compared. Observed by AC3.
- **S5** — id 33. The POSIX branch says what it can. Gone; the pass owes its observation alone. No `os.kill(pid, 0)`
  is left whose error could be misread, `run_tree_kill` reaps the child it killed, and the case asks for the
  `taskkill` step on Windows alone. Observed by AC4.

### The roles arm's breaks and readings (M7, M6, L6)

- **S6** — id 9. Each half of the arm has its own break. Held; the pass owes its observation alone. Unit 52's
  `New arm:` line for that suite stages a patched wait that raises on every call and a stub that exits before it
  writes. The early stop itself is seen to matter by taking it out. Observed by AC5.
- **S7** — id 8. `t` is read, never pinned. Held; the pass owes its observation alone: the `govkit selftest` note of
  `tools/run-gates/selftest-budgets.txt` states `t` and `u`, and its budget is over the formula of both. This pass
  adds no run to that suite. Observed by AC6.
- **S8** — id 32. The maximum counts what ran. Left: the note of the `roles adopter self-test` row names its reading
  command, the field that holds the seconds and `R` as the worst, and never says which rows count. A row whose
  status is `timeout` holds the bound it was killed at, so it would price the budget. The pass adds that `R` is read
  from the rows whose second field is `ok` alone, in the note's last sentence, and moves no other byte of the row
  (§8 F5). Observed by AC7.

### Criteria that read what they claim (M4, M5, L3, M12, L5)

- **S9** — id 6. Unit 52 S24's end state is observed. Held; the pass owes its observation alone. Unit 52 AC13 reads
  the commits of units 45 and 46 by `tools/unattended/lib-unattended.sh#read_attribution_tokens` and finds the ones
  unit 49 AC1 read by trailer. Observed by AC8.
- **S10** — id 13. S21's reads are the real ones. Held; the pass owes its observation alone. Each bullet under
  `**Evidences:**` in the ledgers of units 48 and 49 is one physical line, and unit 52 AC11 finds a wrapped token by
  the join a line grep misses. Observed by AC9.
- **S11** — id 7. AC15 has S26's two branches. Gone; the pass owes its observation alone. Unit 52 S26 settled it:
  `resolve_generated_indexes` admits the symbols render undeclared, so no `dispatch` key owes it. Observed by AC10.
- **S12** — id 15. A key's rows are read as their union. Gone with S11; the pass owes its observation alone, since
  no criterion reads a `dispatch` row for that render. Observed by AC10.
- **S13** — id 34. The red-when is the case neither branch holds. Gone with S11; the pass owes its observation
  alone: unit 52 AC15 reds where the render is neither declared nor an output the driver admits. Observed by AC10.
- **S14** — id 27. A ledger read under either name. Gone; the pass owes its observation alone. Unit 49 AC3 reads the
  budget row and unit 46's spec, and no ledger by a pathspec. Observed by AC11.
- **S15** — id 20. The driver's rule, applied to every commit. Held; the pass owes its observation alone. A commit
  is attributed by its `Pass:` trailer, or by its subject where it has none, through the one reader
  `tools/memory-tree/commit_trailers.py#derive_attribution`, which `read_attribution_tokens` also calls. Observed by
  AC8.

### The guard arm's seam (M8, M11)

- **S16** — id 12. No subprocess route remains. Held; the pass owes its observation alone.
  `check_selftest_guard_inputs` reads coverage through `derive_guard_misses` and the runner's own match, and the
  suite spells neither `read_legs_for` nor `--legs-for`. Observed by AC12.
- **S17** — id 24. The leg sees the checker it loads. Gone; the pass owes its observation alone. No arm of the suite
  loads `tools/check-spec-tokens.py`, by unit 52 §8 F5. The one place the suite names that file is the descriptor of
  a registry entry added in memory, and only its existence is read. So an edit to the checker moves no verdict of
  the leg, and no `{prefix}/check-spec-tokens.py` row is owed. The case that names the file also needs it covered by
  no row (§8 F2). Observed by AC13.

### The deploy descriptor's boundary (M14)

- **S18** — id 31. Every table refused by its shape. Held for the four shapes id 31 names; the pass owes its
  observation alone: `tools/govkit/upgrade_steps.py#target_context` refuses a `prefix` that is no string and a
  `kit`, `kit.<eid>` or `answers` that is no table. An empty `prefix` keeps its default. The keys that boundary does
  not read are unit 60 S15's. Observed by AC14.

### One receipt needle (L2)

- **S19** — id 10. One needle, two shapes. Held; the pass owes its observation alone. `read_receipt_lines` of
  `tools/govkit/selftest.py` answers the lines, and its callers read a yes or no from the list, so unit 52 §8 F10
  needs no second helper. Observed by AC15.
- **S20** — id 21. The second needle is counted. Held; the pass owes its observation alone: every line holding
  `/RECEIPT]` is the helper's or its own case's, as unit 52 AC12 reads it. Observed by AC15.

### apply's problems (L4)

- **S21** — id 17. A problem that spans lines is read right. Held; the pass owes its observation alone. One is still
  possible, since `tools/govkit/govkit.py#Report.emit` prints a problem unescaped. `read_emit_problems` keeps only the
  lines that open `govkit: `, so it passes over a continuation line, and the count and the ids stay right. The one it
  misreads is a continuation that itself opens `govkit: `: the count still holds, and an id can be lost from the
  message (§8 F6). Observed by AC16.

### Unit 50's rows and records (M3, M9, M10, L1)

- **S22** — id 4. SEV and KEEP graded by ask id. Held; the pass owes its observation alone. Unit 50 AC4, as it
  stands, reads one row of each for `TOOL-dFurnishedOrders-68` and `TOOL-dFurnishedOrders-69`. Observed by AC17.
- **S23** — id 28. The precedent's wording stands. Held; the pass owes its observation alone: no SEV or KEEP row of
  this build names the leg. Observed by AC17.
- **S24** — id 19. No re-typed join. Held; the pass owes its observation alone. Unit 50 AC2 reads the broad set from
  `tools/check-spec-tokens.py#derive_guarded_legs`, and the reach is the checker's own lines, by unit 50 AC3 and unit
  57 S1. Observed by AC18.
- **S25** — id 22. Guard rows land with their reach. Gone; the pass owes its observation alone. The guard rows of
  unit 48 landed in its own commit `0a255d782e` with no waiver row, and `ec8714d53a`, unit 50's, wrote the waiver
  rows and asks their reach owed. That is past, and no unit of this build has a guard row left to land here. The rule
  for a later row is unit 61 S4 and S14's. Observed by AC19.
- **S26** — id 5. The minted ids are named. Held; the pass owes its observation alone: unit 50's ledger names both
  asks on its AC4 line. Observed by AC20.
- **S27** — id 26. The renders are in the write set. Held; the pass owes its observation alone. The `dispatch` rows of
  unit 50 name `memory/builds/dFurnishedOrders/README.md` and `memory/backlog/TOOL.md`. Observed by AC20.

## 3. Non-goals (OUT)

- The BLOCKER and the four HIGHs of the same report: `TOOL-dFurnishedOrders-53` (id 11) to
  `TOOL-dFurnishedOrders-57` (id 23).
- Rewording the spec text of units 48 and 50 to 52, or any answer in their ledgers.
- A deploy key `target_context` does not read, and the fields of a `[[decline]]` row: unit 60 S15 and unit 61 S13.
- The report's left-shift gates (the spec-lints, the checklist entries and the policy checks). No
  clause of this build names them.
- Writing the run-state file. S27 reads `dispatch` rows the main loop's `--dispatch` wrote.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-48` — its S14, S17 and S18 guard rows, its `dispatch` key and its AC10 read, which S25, S10 and S11 to S13 read as landed (ids 22, 13, 7, 15, 34)
- **consumes-from** `TOOL-dFurnishedOrders-50` — S1, S5, AC2 to AC4, its Inventory and write set, which S22 to S27 read as landed (ids 4, 28, 19, 22, 5, 26)
- **consumes-from** `TOOL-dFurnishedOrders-51` — the interrupt case, its two `DEAD PROBE` stubs and its cleanup, which S1 to S3 and S5 read and whose stub S4 starts on the base interpreter (ids 1, 30, 2, 29, 33)
- **consumes-from** `TOOL-dFurnishedOrders-52` — S9, S13, S15 to S26, AC1, AC4 to AC6, AC8, AC9, AC11 to AC13, AC15 and §7, which S5 to S21 read, S8 adding one clause to the note S13 holds (ids 33, 9, 8, 32, 6, 13, 7, 15, 34, 27, 20, 12, 24, 31, 10, 21, 17)
- **consumes-from** `TOOL-dFurnishedOrders-54` — the guard answer computed in process by the runner's match, with no checker loaded, which S16 and S17 read (ids 12, 24)
- **consumes-from** `TOOL-dFurnishedOrders-57` — S1's population, the checker's printed `govkit selftest <- ` tokens, which S24 reads (id 19)
- **hands-off** `TOOL-dFurnishedOrders-60` — S1, S3, S8, S14, S15, S17, S18, S20, §5 and AC10 to AC20, which unit 60 S9 to S24 settle (ids 23, 1, 4, 5, 16, 24, 27, 2, 3, 6, 9, 14, 15, 18, 21 and 28 of the eighth audit)
- **hands-off** `TOOL-dFurnishedOrders-61` — S10's ledger-read rule, AC8's attribution probe and the ask rows AC17 reads, which unit 61 S15, S22 and S24 read (ids 4, 16 and 20 of the ninth audit)

## 4. Design

### Why one unit

The minors land on units 48 and 50 to 52. What is left is one expression in the roles suite and one clause in the
note of that suite's budget row, so there is no second half to split off.

### What the pass writes

```
arm 75, case `interrupt`:
    run_bounded([getattr(sys, "_base_executable", None) or sys.executable, <stub>, <pid file>], ...)    S4
selftest-budgets.txt, the roles adopter self-test note, its last sentence:
    R the worst  ->  R the worst of those whose second field is `ok`                                     S8
```

### What it does not check

- A launcher that starts another process and that `sys._base_executable` does not name. The case then prints the
  name of S2's first branch.
- Which rows a reader of the note counts. The sentence is prose, and nothing parses it.
- An id lost to a continuation line that opens `govkit: ` (S21).

### Inventory

None minted: no name, printed token, flag, ask or file.

### Migration

None: no stored data moves.

### Rollout

Live at landing, at order 31, after every unit it lands on. The pass moves no version line; the lander mints what a
landing owes. No path here is on the `watch:` line, so no re-stamp is owed. S4 changes a line of the suite and adds
none, so the `shell-role` ledger does not move.

### Files touched (estimate)

- `tools/roles/adopt-roles.test.sh`
- `tools/run-gates/selftest-budgets.txt`
- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-58-1-acceptance-ledger.md` (its own ledger, dated the day of the pass)

### Alternatives rejected

- **Print both pids and accept a mismatch under a venv (S4).** The check that the stub is the child would then hold
  nothing.

## 5. Production-readiness checklist

- security — no pid number is killed; the case ends the child it started by its own handle.
- perf / scale — none: S4 changes which interpreter starts one stub.
- error / empty / loading states — S8 keeps a killed run from pricing the row. An empty reading stays no reading.
- observability — each `DEAD PROBE` branch keeps its own message.
- risks — a base interpreter that lacks a module the stub needs. The stub imports `os`, `sys` and `time` alone.
- testing — AC1 to AC20 by probes and fixtures; the arm of §7 at the close.
- migration — none.
- user docs — none: a self-test arm and a budget note.

## 6. Acceptance criteria

Two are red at `27ef06cc6e`, AC3 and AC7. Each other criterion observes a held or gone item and says which. A probe of
the case `interrupt` cuts its body from the suite and runs it by `python -B` over the kit's `roles_lib.py`, never the suite.

- **AC1** — When that probe runs with a stub that writes the pid of a process it has reaped, the case prints
  `DEAD PROBE: stub pid is not the child's pid`. With a stub that exits while its helper writes the stub's pid, it
  prints the one line `DEAD PROBE: stub pid <n> not live before the interrupt`, `<n>` the `Popen` pid.
  Red when: a `DEAD PROBE` branch has no fixture that passes every earlier check. It observes S1 and S2, held.
  fixture: stub `.py` files and a pid file under the run's scratch directory.
- **AC2** — When `git grep -n -e read_process_created -e "os\.kill" -- tools/roles/adopt-roles.test.sh` runs, it prints
  nothing, and after each run of AC1 the handle the case holds answers `poll()` with an exit code.
  Red when: the cleanup addresses a pid number, or a stub outlives the case. It observes S3, gone.
- **AC3** — When `git grep -n "_base_executable" -- tools/roles/adopt-roles.test.sh` runs, it prints the stub's launch
  line, and the probe run by a scratch venv's interpreter passes.
  Red when: a venv redirector's pid is compared with the stub's, as at `27ef06cc6e`, where that run prints
  `DEAD PROBE: stub pid is not the child's pid`.
  fixture: a venv under the run's scratch directory. cost: one venv creation.
- **AC4** — When `python -B -c` evaluates the case's own list of the steps it asks for with `os.name` set to `posix`,
  it holds `reap` and `return` alone, and with `nt` it holds `taskkill` first.
  Red when: a POSIX run is failed for a `taskkill` it never starts. It observes S5, gone.
- **AC5** — When the probe runs with a stub that exits before it writes its pid, the case prints
  `DEAD PROBE: stub never started` and returns well inside the case's own bound for the first wait. With the early stop
  for an ended child taken out of the body it prints the same only after that whole bound. Unit 52's `New arm:` line for the suite names both of its stagings.
  Red when: the timing half is never seen red. It observes S6, held.
  figure: 11 s and 47 s over a bound of 45 s, PINNED, 2026-12-23, node d.
- **AC6** — When `python -c` reads the `^govkit selftest` row of `tools/run-gates/selftest-budgets.txt`, its budget is
  at least `ceil(1.5 * (1065 + t + u))` for the `t` and the `u` its own note states.
  Red when: a pinned `t` below the measured one underprices the row. It observes S7, held.
  figure: 1065 PINNED from the note; `t` and `u` DERIVED from the note at the pass.
- **AC7** — When `python -c` reads the `^roles adopter self-test` row of `tools/run-gates/selftest-budgets.txt`, its note
  says that `R` is read from the rows whose second field is `ok`, and its budget and every byte before the clause are
  those at the pass's base. By that sentence a scratch window holding an `ok` row and a `timeout` row with a larger
  fourth field gives the `ok` row's figure.
  Red when: a run that was killed prices the row, as the note admits at `27ef06cc6e`.
  fixture: a scratch `.leg` file under the run's scratch directory.
- **AC8** — When a probe sources `tools/unattended/lib-unattended.sh` and runs `read_attribution_tokens` over this
  build's commits, the ones it gives units 45 and 46 that write outside `memory/` are the ones whose `Pass:` trailer
  names each. A trailerless commit of a scratch repository carries the id its subject names.
  Red when: a pass commit drops out of a unit's write set. It observes S9 and S15, held.
  fixture: a scratch repository under the run's scratch directory.
- **AC9** — When `python -c` joins each `- ` bullet of a scratch ledger with its continuation lines, it finds a token
  that wraps, and `grep -n` does not. Under `**Evidences:**` in the ledgers of units 48 and 49 every line opens `- `.
  Red when: a read the criterion names never runs on the ledger it grades. It observes S10, held.
- **AC10** — When a probe sources the same library and runs `resolve_generated_indexes "$PWD" "" memory`, the answer
  holds `memory/map/generated`.
  Red when: a render the pass regenerates is neither declared nor admitted. It observes S11 to S13, gone.
- **AC11** — When `git ls-files 'memory/builds/dFurnishedOrders/build/*-build-TOOL-dFurnishedOrders-46-*ledger.md'` runs, it
  prints unit 46's acceptance ledger alone, and `grep -n -F -- "-46-ledger"` over unit 49's spec prints nothing.
  Red when: a criterion reads a ledger by a name the tree does not use. It observes S14, gone.
- **AC12** — When `git grep -n -e read_legs_for -e "legs-for" -- tools/govkit/selftest.py` runs, it prints nothing.
  Red when: the arm keeps a reader its fixture cannot reach. It observes S16, held.
- **AC13** — When `git grep -n "check-spec-tokens" -- tools/govkit/selftest.py` runs, it prints one line, the one that
  names `late`. `derive_guard_misses` over `tools/check-spec-tokens.py` and the landed guard answers that path.
  Red when: an arm loads the checker, or a row covers the file the grown-registry case needs uncovered. It observes
  S17, gone.
- **AC14** — When `python tools/govkit/govkit.py apply --target <t>` runs over four scratch targets whose `deploy.toml`
  holds `prefix = 5`, `kit = 5`, `[kit] check-wiring = 5` and `answers = 5`, each exits 2 naming the key, with no
  `Traceback`.
  Red when: a wrong-typed deploy table reaches a dereference. It observes S18, held.
  fixture: four scratch targets, `kits = ["check-wiring"]`, under the run's scratch directory.
- **AC15** — When `git grep -n -F '/RECEIPT]' -- tools/govkit/selftest.py` runs, every line it prints stands in
  `read_receipt_lines` or in that helper's own case.
  Red when: a second needle survives. It observes S19 and S20, held.
- **AC16** — When `read_emit_problems` reads a stdout holding a note, a problem quoting `kit 'a'` whose second line
  opens with spaces, one quoting `entry 'b'` and the total 2, it answers `(2, ['a', 'b'], [])`.
  Red when: a multi-line problem shifts the ids read. It observes S21, held.
- **AC17** — When `grep -n -E "^- (SEV|KEEP) · <ask id> · " memory/builds/dFurnishedOrders/BACKLOG.md` runs for each of
  the two asks unit 50 minted, it prints one SEV and one KEEP row. `grep -n "govkit selftest"` over that file prints
  the two ask rows alone.
  Red when: a disposition row is unobserved. It observes S22 and S23, held.
- **AC18** — When `python -B -c` calls `derive_guarded_legs` of `tools/check-spec-tokens.py` over the landed manifest and
  over a copy in memory without the leg's home rows, the two broad sets match.
  Red when: a copy of the join is graded in place of the join. It observes S24, held.
- **AC19** — When `git show --name-only --format= 0a255d782e` runs, it names `tools/gate-legs.json` and no waiver file,
  and `git show ec8714d53a -- memory/project/spec-token-waivers.txt` adds rows that open `govkit selftest <- `.
  Red when: the history S25 states is not the one the tree holds. It observes S25, gone.
- **AC20** — When unit 50's ledger is read, its AC4 line names both ask ids, and
  `grep -n "TOOL-dFurnishedOrders-50 · reason" memory/builds/dFurnishedOrders/RUN.md` prints rows that name
  `memory/builds/dFurnishedOrders/README.md` and `memory/backlog/TOOL.md`.
  Red when: a minted id or a regenerated render goes unrecorded. It observes S26 and S27, held.

## 7. Gates

`roles adopter self-test` · `recall floor` · `recall floor arms` · `every held leg is budgeted, every budget row resolves` · `leg ceilings clear their evidenced maximum` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/roles/adopt-roles.test.sh · covers AC3 · no new check: arm 75's case `interrupt` starts its stub on the base interpreter, staged by running the case with the landed launch word under a venv's interpreter, after deleting `tools/roles/__pycache__` and running Python with `-B` · none

## 8. Open questions

- **F1 — How many units do the minors take?** Options: (a) one; (b) two, a roles half and a govkit half. Nothing is
  left of a govkit half. RESOLVED (agent, 2026-10-27, delegated): (a), rung 1, BUILD-METHOD M4's one-unit rule.
  widens: none · relaxes: none
- **F2 — Is the `{prefix}/check-spec-tokens.py` guard row owed (S17)?** Options: (a) no row; (b) the row, its reach
  waived and asked. The row was owed for an arm that would load the checker, and none does. (b) would select the leg
  for an edit that cannot move its verdict, and would fail the landed case that needs the file uncovered, which
  unit 52 §8 F6 keeps. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor that yields to unit 52 §8
  F5 and F6. options: (a) > (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F3 — The POSIX branch (S5): fix it, or declare the arm Windows-only?** The case landed with neither: it reads
  the child by its handle on both systems. RESOLVED (agent, 2026-12-23, delegated): the landed case stands, rung 3,
  the one that leaves nothing to build. widens: none · relaxes: none
- **F4 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F5 — Where does the rule that only `ok` rows count live (S8)?** Options: (a) one clause of the note; (b) a filter
  in the command the note names; (c) a parser the note's reader calls. (b) hides a killed run from the person who
  reads the rows, and moves a command unit 52 AC4 reads. (c) has no caller, since a person takes the reading.
  RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor. options: (a) > (b) > (c) · pick: (a) ·
  admitted-by: principle.p18. widens: none · relaxes: none
- **F6 — What does the reader do with a problem that spans lines (S21)?** Options: (a) what it does, passing over a line
  without the `govkit: ` opening; (b) fail as a `DEAD PROBE` when a line between the problems lacks it. (b) fails a
  reading that is right. Neither sees a continuation that opens `govkit: `, and the count holds there too.
  RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor. options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the spec audit of the round-6 promotions' minors batched: 17
  MEDIUM and 10 LOW.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-60, promoted from the spec audit of the round-7 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-61, promoted from the spec audit of the round-8 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-59-spec-audit-round1.md`); nothing else moved.
- rev-4 · 2026-10-28 · §2 S17, S25 · §3 Edges · §4 Rollout, Files touched · §6 AC19 · re-grounded on
  TOOL-dWitnessedBar-11, by the cross-check record
  `build/2026-10-28-build-TOOL-dFurnishedOrders-1-parents-crosscheck.md`, row 127: S17's row goes on
  the `govkit selftest` `[[exempt_leg]]` row at `tools/govkit/registry.toml:439` and is rendered by
  `leg_factory.py --write`, a recorded hand edit standing in where it is not built; S25 lands the
  declaration, the render and the waiver rows in one commit, so AC19's manifest read still holds;
  Files touched gains the registry; nothing else moved.
- rev-5 · 2026-12-22 · §7 · the leg line gains `adopt instructions selftest`, whose guard the Files touched path `tools/govkit/registry.toml` trips; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-1-leg-lines.
- rev-6 · 2026-12-23 · title, §1 to §8, §10 · re-grounded on units 47 to 52 and 57 at `27ef06cc6e`: S4 and S8 are left and every other item reads held or gone; S17's guard row is not owed, since no arm loads the checker, so F2 is resolved again and the registry, the manifest, the waivers and the asks leave the write set; S18's four shapes stand in `target_context`, the other keys being unit 60's; S21 keeps the landed reader; S25 names the two commits as they landed; no ledger owes an answer; the kit-epoch leg leaves the leg line; F5 and F6 are new; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-58-landed-minors.

## 10. Reuse audit

The seams, each read at `27ef06cc6e`:

- `JOB_CHILD_PROGRAM` of `tools/run-gates/measure_legs.py`, whose base-interpreter rule S4 takes, and the case
  `interrupt` of arm 75 in `tools/roles/adopt-roles.test.sh`, which S1 to S6 read.
- The note of the `roles adopter self-test` row in `tools/run-gates/selftest-budgets.txt`, which S8 extends.
- `tools/unattended/lib-unattended.sh#read_attribution_tokens` and `#resolve_generated_indexes`, for S9, S11 to S13
  and S15.
- `check_selftest_guard_inputs`, `derive_guard_misses`, `read_receipt_lines` and `read_emit_problems` of
  `tools/govkit/selftest.py`, for S16, S17 and S19 to S21.
- `tools/govkit/upgrade_steps.py#target_context` for S18, and `tools/check-spec-tokens.py#derive_guarded_legs` for S24.

Nothing is minted. For S4 no existing seam fits beyond the expression itself: a read of the kits for a launch by the base interpreter found
`tools/run-gates/measure_legs.py` and its fixtures alone, which spell the expression inline where they use it, as S4
does. The recall probe returned units 51 and 52, this report's M2, the aReapedSpinner signal-namespace records and
TOOL-aReapedSpinner-10, and a dRedressedBar review, none disagreeing with source.

Recall terms used: `python tools/memory-recall/query.py "how does a self-test arm read a pid's
liveness and kill only the process it started" --terms "pid reuse creation time read_process_created
taskkill stub base executable venv redirector interrupt arm"`
