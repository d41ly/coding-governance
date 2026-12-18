# TOOL-dLinkedLibrary-47 — the `adopt program selftest` leg, which runs the adopt program's plants unit 8's arm line claimed

**Status:** CLOSED · rev-4 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 21 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-47-deviation-471.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-47-deviation-471.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-47-deviation-472.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-47-deviation-472.md) | deviation | — |
| [2026-12-08-build-TOOL-dLinkedLibrary-47-acceptance-ledger.md](../build/2026-12-08-build-TOOL-dLinkedLibrary-47-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-52 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-47-1-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-47-1-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-47-2-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-47-2-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-47-alignment-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-47-alignment-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-47-build-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-47-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 50 at HIGH**, report item **R11**. No other id shares the item.

`TOOL-dLinkedLibrary-8`, CLOSED at `507f1fa94`, declares one `New arm:` line saying
`adopt_program.py --selftest` runs every plant under the `record-kinds` leg. That leg runs
`tools/memory-tree/record_kinds.py#check_record_kinds` and nothing else, and no leg of
`tools/gate-legs.json` runs the adopt program at the head. Unit 8's acceptance ledger,
`memory/builds/dLinkedLibrary/build/2026-12-07-build-TOOL-dLinkedLibrary-8-acceptance-ledger.md`,
answers its AC1 to AC8 by per-plant fixture runs and leaves each arm OWED under `record-kinds`. So a
router regression, writing a split candidate as major say, passes every bar.

This unit adds the leg that runs the program's selftest, through the leg factory, with its meta rows,
and its own ledger names that leg as the home of unit 8's arm. It repairs `TOOL-dLinkedLibrary-8` and
builds one step after it (order 21).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each CLOSED and re-read at the head `507f1fa94`.
`tools/memory-tree/adopt_program.py#run_selftest` runs each plant of
`tools/memory-tree/adopt_program.py#PLANTS` through `tools/memory-tree/adopt_program.py#run_fixture`, in
the order `census`, `practices`, `split`, `floor`, `decline`, `trailers`, `reconstruct`, `origin`, and
exits 1 naming each plant that exited non-zero, else 0; its last line is
`adopt: selftest · <n> plant(s) · PASS`, or `FAIL` and the failed plants. Each plant builds a scratch
adopter under the system temp directory and clears it after. The `split` plant,
`tools/memory-tree/adopt_program.py#check_split_plant`, checks `split never major` by calling the
module-level `tools/memory-tree/adopt_program.py#derive_candidate_routes` in process, and unit 8's
ledger records it MISSED, exit 1, with that function patched to settle a split as major (its AC3
line). The leg factory's verb `tools/run-gates/leg_factory.py#run_new` appends one `[[gate_leg]]` row
to the descriptor of the `--kit` it names, puts `chunk` and `ceiling` under `[gate_leg.gov]`, derives
`tag` by `tools/run-gates/leg_factory.py#derive_leg_tag`, and renders `tools/gate-legs.json` through
`tools/run-gates/leg_factory.py#run_write`; it refuses a leg with no `--enforces`, a tag no principle
row, practice row or practice rule holds, and a `--purpose` over
`tools/run-gates/leg_factory.py#PURPOSE_MAX_CHARS` or equal to another leg's (TOOL-dWitnessedBar-11).
The `python reads` leg's guard arm, `tools/run-gates/py_reads.py#derive_guard_gaps`
(PLAY-dOrderedCharter-67), reds a guarded leg whose Python entry's import closure, sibling kits
reached through a literal `resolve_kit_dir` included, reaches a module outside its guard. Divergence
at the head: the tag rule rev-3 cited, TOOL-dWitnessedBar-51 S12, is no longer that unit's scope
(section 8 F2).

- **S1** — The leg. `python tools/run-gates/leg_factory.py new "adopt program selftest" --kit memory-tree`
  appends one `[[gate_leg]]` declaration to `tools/memory-tree/kit.toml`:

  | Field | Value |
  |---|---|
  | `argv` | `["python3", "{kit}/adopt_program.py", "--selftest"]` |
  | `guard` | `{kit}/`, then `loop/`, `memory-recall/`, `playbook/`, `policy/`, `roles/`, `runlog/` and `unattended/`, each under `{prefix}/` |
  | `subject` | `kit` |
  | `purpose` | `runs the adopt program's plants, each in a scratch adopter` |
  | `enforces` | `["practice.verify"]` (section 8 F2) |
  | `stage` | `["step.test"]` |
  | `chunk`, under `[gate_leg.gov]` | `selftests` |
  | `ceiling`, under `[gate_leg.gov]` | at least twice S2's budget row, DERIVED from that row at the pass |

  The guard is the program's import closure: `derive_guard_gaps` over the rendered row names no
  module outside it. The `unattended/` entry is the one the arm cannot see: the plants' lease
  fixture sources the driver through `tools/loop/breakpoints.py#run_sourced`, a shell read. The
  factory renders the row into `tools/gate-legs.json`; nothing is hand-written there. Observed by
  AC1 and AC5.
- **S2** — Its meta rows, the set `memory/gotchas/a-new-leg-trips-a-growing-set-of-meta-gates.md`
  records, as each file stands at the head:
  - `tools/govkit/subject-pins.tsv`, a GENERATED file: its row is written by
    `python tools/govkit/govkit.py selfcheck --write`, never by hand.
  - `tools/run-gates/selftest-budgets.txt`, one row: the leg's name, its seconds, an empty second
    field, and a note reading `ESTIMATE, not a reading`, naming each plant's wall from
    `python tools/memory-tree/adopt_program.py --fixture --plant <case>` run once per plant at the
    pass, their sum, and the rule that file's header PINS, x1.5 floored at 60.
  - `tools/run-gates/foreign-prefix.gov.test.sh`, one `WHOLE_RUN` entry with the reason its sibling
    rows carry, `a --selftest mode of a shipped engine, so a probe site would be adopter-facing`:
    `adopt_program.py` honours no `FOREIGN_PREFIX_PROBE`, so it runs whole at every prefix.
  - `memory/map/features/memory-tree-hygiene.md`, the leg's name in its `gate-legs` claim, the
    dossier that claims `record-kinds`; the pass then runs
    `python tools/codebase-map/gen_map.py --write`.

  `tools/run-gates/ceiling-evidence.txt` takes no row from this pass: `derive-ceilings.py --write`
  writes it from the runner's own readings, and the precedent `annotations selftest` landed with
  none. Observed by AC3.
- **S3** — The arm reads true. The main loop's close observes `TOOL-dLinkedLibrary-8`'s arm through
  this leg: it stages S1's failing case, sees the leg RED, restores it and sees it GREEN. This unit's
  acceptance ledger records that as a `seen-red` line naming `adopt program selftest`, under its own
  `**Evidences:**` block, and its AC4 answer names the leg as the home of unit 8's AC1 to AC8 arm
  (section 8 F3). Unit 8's landed ledger is not edited. Observed by AC4.

## 3. Non-goals (OUT)

- The `record-kinds` leg and its check: TOOL-dTotalRecall-1's, unchanged.
- The program's plants: `TOOL-dLinkedLibrary-8`'s. The census plants `TOOL-dLinkedLibrary-51` adds,
  and the `split` plant `TOOL-dLinkedLibrary-52` resizes, run under this leg as they land.
- Folding the program's selftest into another selftest leg: section 4, "Alternatives rejected".
- A `FOREIGN_PREFIX_PROBE` site in `adopt_program.py`: a code change to a shipped engine, which
  S2's `WHOLE_RUN` entry makes unneeded.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-8` — `tools/memory-tree/adopt_program.py#run_selftest` and the plants of `tools/memory-tree/adopt_program.py#PLANTS`, which the leg runs, CLOSED at `507f1fa94` (id 50)
- **consumes-from** external — TOOL-dWitnessedBar-11's `tools/run-gates/leg_factory.py#run_new`, CLOSED, built before this build run
- **hands-off** `TOOL-dLinkedLibrary-64` — the `adopt program selftest` declaration, which unit 64 re-guards and re-spells; this unit lands it already in descriptor tokens and guarded over its import closure (ids 30, 15 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `TOOL-dLinkedLibrary-8` section 7, its first `New arm:` line: "`adopt_program.py --selftest` runs
  every plant under the `record-kinds` leg"; its section 2 holds no scope item adding a leg.
- TOOL-dTotalRecall-1 S3 defines `record-kinds` as `python record_kinds.py --check`, an
  `[[exempt_leg]]` row; its rendered row in `tools/gate-legs.json` runs
  `tools/memory-tree/record_kinds.py` with `--check` and nothing else.
- No row of `tools/gate-legs.json` names `adopt_program.py`; `tools/playbook/core.py#run_adopt`
  runs it as a subprocess per verb, never with `--selftest`.
- `derive_guard_gaps` over a row guarding only `{prefix}/lib/` and `{prefix}/memory-tree/`, the
  guard rev-3 named, lists modules of the `loop`, `playbook`, `policy`, `memory-recall`, `roles` and
  `runlog` kits as gaps, and reaches nothing under `lib/` (DERIVED by an in-process call at
  `507f1fa94`). With S1's guard it lists none.
- The precedent rows: `annotations selftest` (TOOL-dLinkedLibrary-7), the newest selftest leg of
  `tools/memory-tree/kit.toml`, declares its guard and `enforces` in the base row and holds a
  subject pin, a budget row marked ESTIMATE, and a `gate-legs` claim in
  `memory/map/features/annotation-style.md`. `gotchas selftest` holds the `WHOLE_RUN` reason S2
  reuses, and its `gate-legs` claim is a seeded row of `memory/map/baseline.txt`, so it is no
  precedent for the claim.

### Files touched (estimate)

- `tools/memory-tree/kit.toml`: S1's declaration, appended by the factory
- `tools/gate-legs.json`: rendered by the factory
- `tools/govkit/subject-pins.tsv`: regenerated by `govkit.py selfcheck --write`
- `tools/run-gates/selftest-budgets.txt`: S2's budget row
- `tools/run-gates/foreign-prefix.gov.test.sh`: S2's `WHOLE_RUN` entry
- `memory/map/features/memory-tree-hygiene.md`: S2's claim
- `memory/guides/SESSION-KICKOFF.md`: its `last-audit` re-stamp, since `tools/gate-legs.json` is on
  its `watch:` list

### Alternatives rejected

- **`record_kinds.py --check` calling the program's selftest.** It mixes a registry check with a
  program's fixtures, and a red fixture would read as a malformed registry.
- **The aggregate under `playbook render selftest` that `TOOL-dLinkedLibrary-46` landed.** It runs
  the code record's modules; the adopt program is another mechanism with its own ceiling.
- **A scratch copy of `adopt_program.py` for AC2.** A copy outside the kit resolves no sibling kit
  through `backlog.resolve_kit_dir`, so every plant exits 2 and the failing case reads as a
  fixture not built; AC2 patches the router in process instead, as unit 8's builder did.

## 5. Production-readiness checklist

- security — the leg runs the plants in scratch repositories under the system temp directory, each
  with a scratch remote; the lease ref is pushed to that remote, never to this repository's.
- perf / scale — the eight plants of `tools/memory-tree/adopt_program.py#PLANTS`, run serially; the
  budget row is an estimate from per-plant readings, and the main loop's first reading of the leg
  re-declares it.
- error / empty / loading states — the selftest's own exit, read by the runner; a plant that cannot
  build its fixture exits 2, and `run_selftest` reds on it.
- observability — the runner names the leg and its verdict; the selftest prints one line per case
  and a summary naming each failed plant.
- risks — the guard goes stale when the program reaches a new kit; `python reads` reds that.
- testing — AC1 to AC5.
- migration — none.
- user docs — none under `help/`: a gate leg is not user-facing.

## 6. Acceptance criteria

- **AC1** — When `python leg_factory.py --list` runs in `tools/run-gates`, it lists
  `adopt program selftest` declared in `tools/memory-tree/kit.toml`; and a probe reading
  `tools/gate-legs.json` finds that row's argv running `tools/memory-tree/adopt_program.py`, its
  `{prefix}` resolved to `tools`, with `--selftest`,
  `chunk` `selftests`, `subject` `kit`, and `enforces` holding `practice.verify`.
  Red when: the leg is hand-written into the manifest, absent, or carries no `enforces`.
- **AC2** — When `python -c` imports `adopt_program` from `tools/memory-tree`, replaces
  `derive_candidate_routes` with a router settling a split candidate `("major", True)`, and calls
  `run_fixture("split")`, it exits 1 and prints `MISSED split never major`; and unpatched,
  `python tools/memory-tree/adopt_program.py --fixture --plant split` exits 0.
  Red when: a router regression passes the plant the leg runs.
- **AC3** — When `grep -c "adopt program selftest" tools/govkit/subject-pins.tsv tools/run-gates/selftest-budgets.txt tools/run-gates/foreign-prefix.gov.test.sh memory/map/features/memory-tree-hygiene.md`
  runs, each file prints 1 or more.
  Red when: a meta row the leg owes is missing.
- **AC4** — When `grep -n "adopt program selftest"` runs over this unit's acceptance ledger, it
  prints a `seen-red` line and the AC4 answer naming the leg as the home of unit 8's arm.
  Red when: the ledger names `record-kinds` as running the program's plants, or carries no
  `seen-red` line for the leg.
  fixture: this unit's acceptance ledger under `memory/builds/dLinkedLibrary/build/`, written at
  the close.
- **AC5** — When `python tools/run-gates/py_reads.py --guards "adopt program selftest"` runs, it
  walks the leg's import closure and prints no gap.
  Red when: a module the selftest imports, `tools/loop/budget.py` say, sits outside the guard.

## 7. Gates

`policy fixtures` · `measure-legs selftest` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `gate-leg conformance` · `core meta-check` · `python reads (a name never bound, an import outside its guard)` · `every held leg is budgeted, every budget row resolves` · `leg ceilings clear their evidenced maximum` · `foreign-prefix parity (every self-test at three prefixes)` · `codebase-map coverage + freshness` · `kickoff-manifest ratchet` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

The leg S1 adds is not on the line above: the leg join resolves names against the manifest at base,
where it does not exist yet.

New arm: tools/memory-tree/adopt_program.py · covers AC2 · the program's plants under the new `adopt program selftest` leg, its failing case `derive_candidate_routes` staged to settle a split candidate major · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Which tag does the leg's `enforces` hold?** Rev-3 took `practice.verify` from
  TOOL-dWitnessedBar-51 S12, which left that unit's scope, so no rule assigns a self-test leg a tag
  at the head; `tools/run-gates/leg_factory.py#run_new` still refuses a leg with none. Options:
  (a) `practice.verify`, a row of `tools/playbook/practices.toml`: the leg exists to re-observe unit
  8's AC1 to AC8, a check that exercises that change; (b) `practice.gate`, which most selftest legs
  of `tools/gate-legs.json` carry, each self-testing a gate engine's own failing cases. The adopt
  program is no gate, so (b) misnames what the leg enforces. Recommendation (a).
  RESOLVED (agent, 2026-12-08, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Where does the arm's evidence land, now that unit 8 closed first?** Unit 8 closed at
  `507f1fa94` with its ledger leaving the arm OWED under `record-kinds`. Options: (a) this unit's
  own acceptance ledger carries the `seen-red` line and names the leg as the arm's home, as
  `memory/HYGIENE.md` "Acceptance ledger" places a seen-red line under the block of the unit that
  adds the gate; (b) a line appended to unit 8's landed ledger, a record of a CLOSED unit.
  Recommendation (a).
  RESOLVED (agent, 2026-12-08, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 50
  (HIGH, item R11).
- rev-2 · 2026-10-27 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-10-28 · S1 · AC1 · re-grounded by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 78: the leg's `enforces` is named,
  `["practice.verify"]`, and AC1 reads it from `tools/gate-legs.json`.
- rev-4 · 2026-12-08 · section 1 · section 2 preconditions, S1, S2, S3 · section 3, Edges · section 4
  Evidence, Files touched, Alternatives rejected · section 5 · AC1 to AC4, AC5 added · section 7 ·
  section 8 F2, F3 added, resolved · re-aligned to `507f1fa94` by the brief
  2026-12-08-prompt-TOOL-dLinkedLibrary-47-alignment-brief, items R1 to R3 and its re-verification.
  R1: every precondition re-read at the head and cited by path and symbol; TOOL-dWitnessedBar-51 S12
  no longer assigns `practice.verify`, so F2 re-grounds the tag; rev-3's guard fails the guard arm of
  `tools/run-gates/py_reads.py`, landed after base, and S1's guard is re-derived from the import
  closure, `{prefix}/lib/` leaving it and `unattended/` joining for the shell read the arm does not
  walk. R2: `tools/govkit/subject-pins.tsv` is generated, so S2 names its generator;
  `tools/run-gates/ceiling-evidence.txt` is generated from the runner's readings, so it leaves S2,
  AC3 and Files touched; the budget row follows the `annotations selftest` ESTIMATE form; the
  `gate-legs` claim's precedent moves off `gotchas selftest`, whose claim is a baseline row. R3: unit
  8 CLOSED with its arm OWED under `record-kinds`, so S3, AC4 and F3 move the arm's evidence into this
  unit's own ledger; AC2 patches `derive_candidate_routes` in process, a scratch copy resolving no
  sibling kit; the plant set is `tools/memory-tree/adopt_program.py#PLANTS`. AC5 observes the guard.
  Bare line cites re-spelled; `memory/map/generated/` left out of Files touched, the pass running
  `gen_map.py --write`; `memory/guides/SESSION-KICKOFF.md` joins for its `watch:` line; the leg line
  re-derived by `check-spec-tokens.py --legs-for` over the paths left, gaining `gate-leg conformance`,
  `core meta-check`, `python reads`, `leg ceilings clear their evidenced maximum` and
  `kickoff-manifest ratchet`. Hand-offs: TOOL-dLinkedLibrary-64's S10 and S20 find the declaration
  already guarded over its closure and spelled in descriptor tokens, its AC8 reading true unchanged;
  TOOL-dLinkedLibrary-8's hands-off bullet, naming its own ledger for the arm, is CLOSED and not
  rewritten, the move recorded here.

## 10. Reuse audit

The seams extended are TOOL-dWitnessedBar-11's leg factory, `tools/run-gates/leg_factory.py#run_new`,
and the precedent selftest legs' meta rows, `annotations selftest` for the base-row guard, budget row
and claim and `gotchas selftest` for the `WHOLE_RUN` reason; nothing new is minted but the leg's
declaration. `python tools/codebase-map/reuse_lookup.py "declare a gate leg that runs a program's
selftest plants"` ranked `run`, `legs`, `leg` and `run_selftest_cases`, none a leg declaration, so
no existing seam fits beyond the factory. No existing leg runs `adopt_program.py`, so no leg can host
the selftest as `playbook render selftest` hosts unit 46's aggregate.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
