# TOOL-dLinkedLibrary-46 — the code record's selftest aggregate, which runs the code reader's and the enrichment's selftests under the `playbook render selftest` leg the arm lines claimed

**Status:** CLOSED · rev-5 · 2026-12-07 · node d · Tier-2 · base 5fede642 · streams tooling · order 19 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-46-deviation-461.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-46-deviation-461.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-46-deviation-462.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-46-deviation-462.md) | deviation | — |
| [2026-12-07-build-TOOL-dLinkedLibrary-46-acceptance-ledger.md](../build/2026-12-07-build-TOOL-dLinkedLibrary-46-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-46-1-prompt-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-46-1-prompt-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-46-2-spec-writer.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-46-2-spec-writer.md) | log | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-46-alignment-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-46-alignment-brief.md) | journal | — |
| [2026-12-07-prompt-TOOL-dLinkedLibrary-46-build-brief.md](../prompts/2026-12-07-prompt-TOOL-dLinkedLibrary-46-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 25 unit specs
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 49 at HIGH**, report item **R10**. No other id shares the item.

The New arm lines of `TOOL-dLinkedLibrary-14` and `TOOL-dLinkedLibrary-15` say
`tools/playbook/gov_code.py --selftest` and `tools/playbook/code_enrich.py --selftest` run under a leg
beside the record's own selftest. No leg calls either module. The record's own `--selftest` is on the
bar: `tools/playbook/adopt-playbook.sh` ends with it, and the `playbook render selftest` leg runs that
script. `TOOL-dLinkedLibrary-21`, closed, put its ctags arms inside that same selftest
(`tools/playbook/code_record.py#run_selftest`), so its arms already run there. A regression in either
of the two new modules would pass every bar.

This unit makes `code_record.py --selftest` run the two modules' selftests after its own arms, so the
landed `playbook render selftest` call reaches them with no new leg, as section 8 F3 settles. It
repairs units 14, 15 and 21, and builds one step after the last of them, `TOOL-dLinkedLibrary-15`
(order 19).

## 2. Scope (IN)

- **S1** — The aggregate, in `tools/playbook/code_record.py#run_selftest`. After its own arms, the
  ctags arms of TOOL-dLinkedLibrary-21 section 2 S6 among them, it runs
  `tools/playbook/gov_code.py --selftest` and then `tools/playbook/code_enrich.py --selftest`, each as a
  subprocess through `sys.executable`, found beside `code_record.py` in the kit's own directory. The
  population is a fixed tuple of those two file names, run serially, so the fan-out is bounded at
  two. It prints one line per module, its own arms first as `code_record.py`:
  `code selftest — <file name> · exit <n> · <seconds>s`, or `code selftest — <file name> · absent`
  for a module file that does not exist. It exits 2 when any module file is absent, else 1 when its
  own arms or any module exit non-zero, else 0. Observed by AC1 and AC2.
- **S2** — The leg, as declared at the head: `playbook render selftest`, a `[[gate_leg]]` of
  `tools/playbook/kit.toml` rendered into `tools/gate-legs.json`, argv
  `bash`, then `adopt-playbook.sh` under `{prefix}/playbook/`, then `--selftest`, chunk `selftests`, subject `kit`, its guard
  holding `{prefix}/playbook/`. That script's last command is `code_record.py --selftest`, whose
  status is the script's, so S1's exit is the leg's. The declaration, its guard and its meta rows do
  not change. Its budget row in `tools/run-gates/selftest-budgets.txt` (60 s, PINNED at
  `b1301b392`) moves only when AC4's reading exceeds it, the reading written into the row's reason.
  Observed by AC3 and AC4.
- **S3** — No leg named `code record selftest`. Where `TOOL-dLinkedLibrary-15` section 2 S6 lands its
  `code-purpose-pending` `[[ledger]]` table in `tools/playbook/kit.toml` with
  `leg = "code record selftest"`, this pass re-points it to `leg = "playbook render selftest"`, the
  leg that runs that module's arms under S1 (section 8 F4). Observed by AC5.

## 3. Non-goals (OUT)

- The `code record` leg and its `--check`: TOOL-dTotalRecall-8's, unchanged.
- The modules' plants: each unit's own; this unit runs them.
- A new leg, or a leg per module: section 8 F3 and section 4 "Alternatives rejected".
- The UNARMED branch of `tools/playbook/adopt-playbook.sh`, which skips the record's selftest in an
  install with no memory-tree or policy kit: it skips the aggregate with it, unchanged.
- A per-module timeout: the leg's `ceiling` bounds a hung module.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-14` — `tools/playbook/gov_code.py --selftest`, its section 2 S9 plants, which S1 runs (id 49)
- **consumes-from** `TOOL-dLinkedLibrary-15` — `tools/playbook/code_enrich.py --selftest`, its section 2 S9 plants, which S1 runs, and its section 2 S6 `[[ledger]]` table, whose `leg` S3 re-points (id 49)
- **consumes-from** `TOOL-dLinkedLibrary-21` — its ctags arms, inside `tools/playbook/code_record.py#run_selftest` by its section 2 S6 and its section 7 `New arm:` line, which S1 runs as the record's own arms; no module of its own (id 49)
- **consumes-from** external — TOOL-dTotalRecall-8's `tools/playbook/code_record.py`, with its `--selftest` run as the last command of `tools/playbook/adopt-playbook.sh` under the `playbook render selftest` leg, built before this build run
- **hands-off** `TOOL-dLinkedLibrary-64` — no `code record selftest` declaration and no re-rendered map, so the declaration its S11, S20 and S22 re-guard, re-spell and complete with `CARDS.md` is not built (ids 31, 15, 22 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `tools/playbook/kit.toml` declares the `code record` leg with argv
  `python3 {prefix}/playbook/code_record.py --check`, and the `playbook render selftest` leg with argv
  `bash`, then `adopt-playbook.sh` under `{prefix}/playbook/`, then `--selftest`, `chunk = "selftests"` and `ceiling = 300` (PINNED at
  `b1301b392`) in its `[gate_leg.gov]` table, whose guard holds `{prefix}/playbook/`.
  `tools/gate-legs.json` carries the same row.
- `tools/playbook/adopt-playbook.sh`, its block "THE CODE RECORD'S ARMS", ends the script with
  `"$PY_BIN" "$HERE/code_record.py" --selftest`, "the script's last command, whose status is the
  script's", behind the UNARMED check for the memory-tree and policy kits.
- `tools/playbook/code_record.py#run_selftest` prints one `arm ok` or `arm FAIL` line per arm, then
  `PASS — the code record's arms` or a `FAIL` count, and returns 0 or 1;
  `tools/playbook/code_record.py#main` returns it under `--selftest`, after resolving the git top
  level of the working directory.
- `tools/playbook/kit.toml`'s `[[files]]` table ships `include = ["**"]` to `{prefix}/playbook/`, so
  both modules ship beside `code_record.py` in every install.
- The `playbook render selftest` leg already holds its rows in `tools/govkit/subject-pins.tsv`,
  `tools/run-gates/selftest-budgets.txt`, `tools/run-gates/ceiling-evidence.txt` and
  `tools/run-gates/foreign-prefix.gov.test.sh`'s `WHOLE_RUN` list.
- `tools/memory-tree/legacy_ledger.py#LEDGER_FIELDS` requires a `[[ledger]]` table's `leg` and
  checks it against no manifest, so a `leg` naming an absent leg reads green.
- `git grep -n "code record selftest" -- tools/` prints nothing at `b1301b392`.

### Files touched (estimate)

- `tools/playbook/code_record.py`: S1
- `tools/playbook/kit.toml`: S3, when unit 15's ledger table names `code record selftest`
- `tools/run-gates/selftest-budgets.txt`: S2, only when AC4's reading exceeds the row

### Alternatives rejected

- **A new `code record selftest` leg.** It runs the record's arms a second time per bar run and owes
  a set of meta rows for a population the landed leg already reaches (section 8 F3).
- **One leg per module.** Two legs cost two sets of meta rows for plants that share a kit and a
  ceiling; the aggregate names the failing module, which is what a per-module leg would add.
- **Folding the selftests into `code_record.py --check`.** The check grades the tree; mixing plants into
  it makes a fixture failure read as a stale record.

## 5. Production-readiness checklist

- security — the leg runs the kit's own selftests in scratch trees; no new write path into the repo.
- perf / scale — the leg's time grows by the two modules' selftests; AC4 reads them against the
  budget row.
- error / empty / loading states — an absent module exits 2 naming it, never a green aggregate.
- observability — one line per module, its exit and its seconds.
- risks — a slow module plant raises the leg's time; the budget row names the measurement.
- testing — AC1 to AC5.
- migration — none.
- user docs — none under `help/`.

## 6. Acceptance criteria

- **AC1** — When `python tools/playbook/code_record.py --selftest` runs from the repository root at
  this pass's tip, it prints a `code selftest` line for `code_record.py`, `gov_code.py` and
  `code_enrich.py`, in that order, each `exit 0`, and exits 0.
  Red when: a module's selftest is not run.
- **AC2** — When `tools/` is copied to a scratch directory and the copy's `gov_code.py` is replaced by a
  file that exits 1, `python <scratch>/tools/playbook/code_record.py --selftest` run from the
  repository root exits 1 with `code selftest — gov_code.py · exit 1`; with the copy's
  `code_enrich.py` removed it exits 2 with `code selftest — code_enrich.py · absent`.
  Red when: a broken module passes the aggregate, or a missing one reads green.
- **AC3** — When a probe reads `tools/gate-legs.json`, the `playbook render selftest` row's argv is
  `bash`, then `adopt-playbook.sh` under `{prefix}/playbook/`, then `--selftest` and its guard holds `{prefix}/playbook/`, and
  `tail -n 2 tools/playbook/adopt-playbook.sh` prints the `code_record.py --selftest` call before the
  closing `fi`.
  Red when: the aggregate is not the leg's last command, or a change under `tools/playbook/` does not
  trip the leg.
- **AC4** — When AC1's run prints its module lines, the `gov_code.py` and `code_enrich.py` seconds,
  summed and times 1.5 (PINNED, the multiplier that row's reason applies), added to the figure the `playbook render selftest` row's reason in
  `tools/run-gates/selftest-budgets.txt` states, are at or under that row's budget, or the row has
  moved with the reading in its reason.
  Red when: the leg's cost passes its budget and the row is unmoved.
  figure: the seconds are DERIVED by AC1's run; the budget is the row's at the pass's tip.
- **AC5** — When `git grep -n "code record selftest" -- tools/` runs at this pass's tip, it prints
  nothing.
  Red when: a declaration names a leg that does not exist.
  fixture: the `code-purpose-pending` `[[ledger]]` table in `tools/playbook/kit.toml`, written by
  `TOOL-dLinkedLibrary-15`'s pass.

## 7. Gates

`playbook render selftest` · `code record` · `policy fixtures` · `recall floor arms` · `govkit acceptance matrix` · `kit epoch (shipped bytes move, the version moves)` · `foreign-prefix parity (every self-test at three prefixes)` · `every held leg is budgeted, every budget row resolves` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

New arm: tools/playbook/code_record.py · covers AC1 AC2 · the aggregate in `code_record.py --selftest`, run as the last command of `tools/playbook/adopt-playbook.sh` under the `playbook render selftest` leg, its failing case staged by a `gov_code.py` that exits 1 and an absent `code_enrich.py` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits a clause
  each repaired unit carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung
  3, the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does a promotion that repairs three units sit?** Options: (a) one step after the last of
  them in order, `TOOL-dLinkedLibrary-15` at 18; (b) one step after `TOOL-dLinkedLibrary-14`, the report's
  reference, at 18, tied with unit 15. (b) runs before `code_enrich.py` exists, so S1 cannot pass (veto
  1). RESOLVED (agent, 2026-10-26, delegated): (a), order 19. widens: none · relaxes: none
- **F3 — A new leg, or the landed `playbook render selftest` call?** The goal's premise was that no
  leg runs `code_record.py --selftest`. One does: `tools/playbook/adopt-playbook.sh` ends with it, and
  the `playbook render selftest` leg runs that script (record
  `2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck`, row 31). The modules still run under no
  leg. Options: (a) no new leg: S1's aggregate rides the landed call; (b) a new `code record selftest`
  leg on `tools/playbook/kit.toml`, the record's own arms then running twice per bar run; (c) a new
  leg running the modules' selftests alone, the record's arms left to `playbook render selftest`.
  Recommendation: (a): one bar run per plant, no meta rows, and the arm lines of units 14 and 15 name
  a leg that exists today; the aggregate's time then counts against `playbook render selftest`'s
  budget, read by AC4. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — Who re-points unit 15's ledger `leg`?** `TOOL-dLinkedLibrary-15` section 2 S6 lands
  `leg = "code record selftest"`, a leg F3's (a) never declares, and its pass runs before this one.
  Options: (a) this pass re-points the value in `tools/playbook/kit.toml` to `playbook render selftest`
  when it is there, an edit the repair unit for id 49 owns; (b) leave it to a correction of unit 15's
  spec, a hand-off this unit cannot make land. (b) leaves AC5 red whenever unit 15 builds as specced
  (veto 1). RESOLVED (agent, 2026-12-07, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 49
  (HIGH, item R10).
- rev-2 · 2026-10-27 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-10-28 · S2 · section 4 Evidence · AC3 · re-grounded by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 76: the leg's `enforces` is named,
  `["practice.verify"]`, and AC3 reads it from `tools/gate-legs.json`.
- rev-4 · 2026-12-03 · section 1 · S1, S2 · section 3 Edges · section 4 Evidence, Files touched · AC3 · section 7 New arm · section 8 F3 added, open · the goal's premise is restated: the `code record` leg is the playbook-render kit's, and `code_record.py --selftest` already runs under `playbook render selftest` through `adopt-playbook.sh`; S1's and S2's paths are re-pointed at `tools/playbook/`, and whether the aggregate hangs on that landed call or on a new leg is the open fork F3, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 31.
- rev-5 · 2026-12-07 · title · section 1 · S1, S2, S3, S4 · section 3, Edges · section 4 Evidence, Files touched, Alternatives rejected · section 5 · AC1 to AC5 · section 7 · section 8 F3, F4 added · section 10 · by the brief 2026-12-07-prompt-TOOL-dLinkedLibrary-46-alignment-brief, items R1 to R3 and its re-verification, against the run branch's head `b1301b392`: R1, no `code_ctags.py` exists, so the Edges bullet from TOOL-dLinkedLibrary-21, S1's module list, AC1, AC2 and the New arm line drop the ctags pack selftest, its arms read inside `tools/playbook/code_record.py#run_selftest` by unit 21's section 2 S6, and the `none:<ext>` entry is left to unit 21's spec; R2, every module is spelled `tools/playbook/gov_code.py` or `tools/playbook/code_enrich.py`, and S1 runs the two `--selftest` commands the New arm lines of TOOL-dLinkedLibrary-14 rev-5 and TOOL-dLinkedLibrary-15 rev-4 name; R3, F3's (a), resolved at rev-4 but never folded, is folded: S2 is the landed `playbook render selftest` declaration of `tools/playbook/kit.toml` as it stands, no factory call, no `code record selftest` leg, and rev-4's S3 meta rows and S4 ledger lines are dropped, the leg's rows already present; R4, AC3 reads that leg's argv and guard and the script's last command, and AC4 its budget row, in place of the new leg's rows; R5, rev-4's bare line cites of the `gotchas selftest` precedent leave with its meta rows, and every section sign before a digit is spelled by name; R6, `tools/memory-tree/legacy_ledger.py#LEDGER_FIELDS` checks a ledger's `leg` against no manifest, so unit 15's `leg = "code record selftest"` would name an absent leg green, and the new S3 and F4 re-point it, AC5 observing it; R7, `memory/map/generated/` and the `tools/gate-legs.json` render leave Files touched, no path left is on the `watch:` list of `memory/guides/SESSION-KICKOFF.md`, and the leg line gains `policy fixtures`, re-derived by `check-spec-tokens.py --legs-for` over the paths left, every guard broad, names the legs those paths run. Hand-offs: TOOL-dLinkedLibrary-14 and TOOL-dLinkedLibrary-15 name `playbook render selftest` where their New arm lines and section 3 Edges say `code record selftest`, and unit 15's S6 ledger `leg` with them; TOOL-dLinkedLibrary-21's arms need nothing of it; TOOL-dLinkedLibrary-64's S11, S20, S22 and AC8 lose the `code record selftest` declaration they complete.

## 10. Reuse audit

The seam extended is `tools/playbook/code_record.py#run_selftest`, which the landed
`playbook render selftest` leg already reaches through `tools/playbook/adopt-playbook.sh`, so no leg,
manifest row or meta row is added.
`python tools/codebase-map/reuse_lookup.py "run sibling module selftests as subprocesses and report each exit"`
ranked `run`, `report`, `run_git` and `run_selftest_cases`. `tools/loop/loop_lib.py#run_selftest_cases`
runs cases in process through one `main`, and lives in the loop kit, which the playbook-render kit does
not require, so no existing seam fits the subprocess aggregate and S1 adds it to `code_record.py`.

Recall terms used: `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
