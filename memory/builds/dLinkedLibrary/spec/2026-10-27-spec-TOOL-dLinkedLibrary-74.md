# TOOL-dLinkedLibrary-74 — the spec audit of units 54 to 64: its medium and low findings, batched

**Status:** CLOSED · rev-6 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 30 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-74-deviation-741.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-74-deviation-741.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-74-deviation-742.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-74-deviation-742.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-74-deviation-743.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-74-deviation-743.md) | deviation | — |
| [2026-12-13-build-TOOL-dLinkedLibrary-74-acceptance-ledger.md](../build/2026-12-13-build-TOOL-dLinkedLibrary-74-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-74-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-74-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-build-brief.md) | journal | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-74-rev6-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-74-rev6-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-68 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 54 to 64
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-54-spec-audit.md`) confirmed
19 MEDIUM and 10 LOW findings (PINNED by that record).
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes them into
one batch unit, and this is it; each finding is its own scope row by report id, S1 to S29.

**Rows left to build at rev-6.** Rev-6 re-read every row against the run head `040f241b8`, after units 54,
56, 57, 58, 59, 66 and 68 went WONTDO, units 19, 55, 60, 61, 63, 65 and 67 closed, and unit 64 moved to
its rev-7 contract. Four rows stay to build: S14, S18, S21 and S26, each observed by its criterion in §6.
The other twenty-five rows are held by the built tree, moved into unit 64's rev-7 scope, or went with a
WONTDO unit, and §2's table names which for each (all counts DERIVED from §2). The unit builds after every
unit it repairs (order 30), so S26 extends a plant unit 64's pass writes.

One unit and not two: the four rows write three kits, each a few lines, and no split by
`doc.build-method#m6-passes-commits-parallelism` leaves a write set worth a pass of its own.

## 2. Scope (IN)

Each row of rev-5, re-read at `040f241b8` by this revision's probes (§4 Evidence). A row that does not
stay is NOT OBSERVED here and carries no criterion: its pass writes nothing for it, and the pass's
acceptance ledger copies its line.

| Row | Id | At `040f241b8` | Evidence |
|---|---|---|---|
| S1 | 1 | held | Unit 55's ledger AC1 observes its red half on the stripped-block copy, exit 2; unit 55 rev-3 carries unit 66's arm, so no AMENDED answer is owed. |
| S2 | 34 | goes with unit 54 | Unit 54 is WONTDO and wrote no acceptance ledger, so its AC3 has no answer to amend. |
| S3 | 3 | goes with unit 54 | The same: its AC1 has no ledger. `grep -c "lib/" tools/check-microformats.sh` prints 0, so the count it amended reads green. |
| S4 | 23 | held | Unit 43 built the header: `tools/check-microformats.sh@c4bb01b2f8d7:29` says the gate ships alone, and the absent-block refusal at `tools/check-microformats.sh@c4bb01b2f8d7:288` names the gov library directory; no line spells `lib/`. AC2 has no row. |
| S5 | 4 | goes with units 59 and 68 | The order check and the `derive_row_re` read were never built; `git grep -l "log-diff" -- tools` prints nothing. AC3 has no row. |
| S6 | 38 | goes with unit 59 | The docstring it corrects was never built. |
| S7 | 12 | held by unit 67 | `tools/memory-tree/gotchas.py#resolve_observed_argv` hands `Popen` the kit's resolved bash, so the grandchild no longer runs under WSL in another namespace. |
| S8 | 42 | held by unit 67 | The plant names its interpreter by the shlex-quoted `sys.executable`, so no 9009 stub exits before the bound; a missing pidfile fails the case as an `UNEXPECTED` exception in `arm`, never as a pass. AC4 has no row. |
| S9 | 11 | held | Unit 61's ledger AC2 compares the two slices piped through `tr -d '\r'`. AC5 has no row. |
| S10 | 26 | held | `tools/memory-tree/gotchas.py`, `tools/run-gates/regen.py` and `tools/loop/loop_witness.py`, every host of the `run_tree_kill_py` block, import `signal` at module level. AC6 has no row (§8 F4). |
| S11 | 13 | goes with unit 57 | It imaged the conf on every row for unit 57's S1 to read, which unit 57's F2 leaves unbuilt; `tools/govkit/steps/retire_reuse_lookup.py#derive_paths` images the paths `up` writes, as TOOL-dSafePassage-1 §4 states. AC7 has no row. |
| S12 | 37 | goes with unit 58 | It handled the null conf entry S11 would write, which no image holds. AC8 has no row. |
| S13 | 5 | held by unit 64 | Unit 64 rev-7 holds its S15 and keeps no AC12, the per-dossier grep evidencing that held row, so no AMENDED answer is owed. AC9 has no row. |
| S14 | 7 | stays | Built below. |
| S15 | 22 | goes with unit 56 | `git grep -n "region_nth" -- tools skills` prints nothing, so no inline copy exists to class as factory. AC11 has no row. |
| S16 | 29 | moved to unit 64 | Unit 64 rev-7 S13 lands the `set_region` refusal in each copy `git grep -l '^# >>> region_py' -- tools skills` lists, and its Files touched moves each kit's version constant with its marker. AC12 has no row. |
| S17 | 30 | goes with unit 56 | `tools/run-gates/run-gates.test.sh` reads no `mempause_sh` slice through a region reader. AC13 has no row. |
| S18 | 41 | stays, narrowed | Built below. |
| S19 | 43 | held | `tools/memory-tree/gotchas.py#run_bounded` writes each observed run's output to a `tempfile.TemporaryFile()`, outside the scratch clone. AC15 has no row (§8 F4). |
| S20 | 6 | held | `git grep -nE 'unit\.reuse\.[A-Za-z0-9_]+-[0-9]+' -- tools memory/map` prints nothing; `tools/memory-tree/reuse_entries.py#run_propose` forms the tag from the part's dotted stem, and unit 19's calls write no tag. AC16 has no row. |
| S21 | 16 | stays | Built below. |
| S22 | 17 | held | `grep -ci "replay harness\|rank_harness\|replay-phrases" tools/codebase-map/kit.toml` prints 0. AC18 has no row. |
| S23 | 28 | held | `python tools/codebase-map/gen_map.py --check` exits 0. AC19 has no row. |
| S24 | 31 | held | `tools/run-gates/regen.py#run_command` over `bash -c "sleep 5"` with a bound of 1, `BASH` set as `tools/run-gates/regen.py#main` sets it, returned `TIMEOUT` in about 1 s (DERIVED, this revision's probe). AC20 has no row. |
| S25 | 32 | held, and its `region_nth` half goes with unit 56 | Every `# >>> run_tree_kill_py` opener carries `canonical copy: run_tree_kill.py in the gov lib dir`, the four lines byte-identical. AC21 has no row. |
| S26 | 44 | stays, rewritten | Built below, on unit 64 rev-7 S14's seam (§8 F3). |
| S27 | 45 | goes with unit 56 | No `mempause_sh` slice through `region_nth` exists. AC23 has no row. |
| S28 | 46 | held | Unit 43's refusal names both causes: over a scratch charter holding the pair plus a prefixed opener line, the gate exited 2 printing `malformed: the closer precedes the opener, or a line begins with a marker and is not it`. AC24 has no row (§8 F4). |
| S29 | 36 | goes with unit 57 | It read S11's entry. |

- **S14** — id 7, M11. `tools/memory-tree/reuse_entries.py#run_propose` refuses today only where a record of
  the same date and unit id exists. Before the edit tool runs, `propose` also exits 2, naming the record and
  writing nothing, when any record under the build's `build/` folder whose name matches
  `tools/memory-tree/reuse_entries.py#PROPOSAL_RE` is live and proposes the same part: live is
  `tools/memory-tree/reuse_entries.py#read_disposition` reading `proposed`, and the part is the name its
  title line carries, as `tools/memory-tree/reuse_entries.py#render_proposal_record` writes it. A record
  carrying a `- **Disposition:**` line does not refuse. The `refile-later-date` plant joins
  `tools/memory-tree/reuse_entries.py#PLANTS`. Observed by AC10.
- **S18** — id 41, M15, narrowed. In a GitLab job, a line keyed `secrets:` or `id_tokens:` reads
  `refused: unreadable credentials <key>`, `<key>` the key's name. The test sits in
  `tools/memory-tree/adopt_program.py#read_ci_jobs` after the variable-reference test, so every earlier
  reason keeps its spelling. The `ci-census` plant gains a GitLab job of each key whose script names no
  credential, in `tools/memory-tree/adopt_program.py#FX_CI_TREE` with its expected state in
  `tools/memory-tree/adopt_program.py#FX_CI_STATES`. The `ci-job` row of `help/adopt.md` names both keys.
  The rest of rev-5's S18 holds: the rule reads every line of a job's block, `variables:` and an Azure
  step's `env:` included. Observed by AC14.
- **S21** — id 16, L2. The SCOPE paragraph of `tools/run-gates/kit.toml`'s withheld-suites comment
  (`tools/run-gates/kit.toml@806250ffbf32:45`) no longer claims a `cp -r` copy-install step for this kit,
  which `WIRE-INTO-PROJECT.md` does not hold, and points a reader at the canary's header for what a copy of
  the kit needs, `tools/run-gates/run-gates.test.sh@f010fc0e1a58:82` naming that the harness ships with the
  kit and the lib directory never travels. Observed by AC17.
- **S26** — id 44, L7, rewritten on unit 64 rev-7 S14 (§8 F3). The `bad-values` plant of
  `tools/codebase-map/dossier_move.py`, which unit 64's pass writes, gains a `--build` value and a `--unit`
  value each ending in a newline, and asserts each exits 2 naming the value, the scratch tree unchanged.
  It stages the finding's defect, a `$`-anchored `match` admitting a trailing newline, against the
  validation 64 S14 builds on `BUILD_SLUG_RE` and `tools/memory-tree/id_grammar.py#parse_id_parts`.
  Observed by AC22.

## 3. Non-goals (OUT)

- The HIGH findings of the same audit: units 65 to 73, one per id.
- Re-opening any unit's design: each row corrects the built code or records where the finding lands.
- A gate per left-shift the report proposes: every row lands on an existing arm, plant or comment.
- Any row §2 names held, moved or gone: its pass writes nothing for it.
- `--unit` and `--build` validation itself: unit 64 rev-7 S14's.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-54` — AC1, AC3, S3's exit and S4's header, which unit 43 built before 54 went WONTDO, so S2 and S3 go with 54 and S4 and S28 are held (ids 34, 3, 23, 46)
- **consumes-from** `TOOL-dLinkedLibrary-55` — AC1, which its own ledger observes on the stripped-block copy, so S1 is held (id 1)
- **consumes-from** `TOOL-dLinkedLibrary-56` — the inline `region_nth` copy and its `mempause_sh` slice, which do not exist, so S15, S17, S25's half and S27 go with 56 (ids 22, 30, 32, 45)
- **consumes-from** `TOOL-dLinkedLibrary-57` — the before-image read and the witness, which its F2 leaves unbuilt, so S11 and S29 go with 57 (ids 13, 36)
- **consumes-from** `TOOL-dLinkedLibrary-58` — the absent-conf image and `down`, which no image holds, so S12 goes with 58 (id 37)
- **consumes-from** `TOOL-dLinkedLibrary-59` — S2's order check and the module docstring, never built, so S5 and S6 go with 59 (ids 4, 38)
- **consumes-from** `TOOL-dLinkedLibrary-60` — `propose`'s record-name refusal, which S14 widens to a live proposal of the part on any date, and its dotted tag, which holds S20 (ids 7, 6)
- **consumes-from** `TOOL-dLinkedLibrary-61` — `run_tree_kill_py`, `run_bounded`'s output file and AC2, which hold S9, S10, S19, S24 and S25 (ids 11, 26, 43, 31, 32)
- **consumes-from** `TOOL-dLinkedLibrary-63` — S3's credential rule and the `ci-census` plant, which S18 widens to GitLab's `secrets:` and `id_tokens:` keys (id 41)
- **consumes-from** `TOOL-dLinkedLibrary-64` — S14's validation and its `bad-values` plant, which S26 extends; its rev-7 S13 and held S15 and S19, which take S16 and hold S13 and S22 (ids 44, 29, 5, 17)
- **consumes-from** `TOOL-dLinkedLibrary-19` — the migration's calls, which write no reuse-entry tag, so S20 is held (id 6)
- **consumes-from** `TOOL-dLinkedLibrary-65` — the guard's `region_sh` line, which S2 would have recorded in 54's ledger, so S2 goes with 54 (id 34)
- **consumes-from** `TOOL-dLinkedLibrary-66` — the stripped-block arm, which unit 55 rev-3 carries, so S1 is held (id 1)
- **consumes-from** `TOOL-dLinkedLibrary-67` — the resolved bash and the interpreter named by path in `observe-tree-hang`, which hold S7 and S8 (ids 12, 42)
- **consumes-from** `TOOL-dLinkedLibrary-68` — the classification's `derive_row_re` read, never built, so S5 goes with 68 (id 4)
- **hands-off** `TOOL-dLinkedLibrary-75` — AC16's tag sweep, held at `040f241b8` with no hyphenated tag in the tree, which unit 75 re-reads with a hyphen-admitting feature class (id 25 of the spec audit of units 65 to 74)
- **hands-off** `TOOL-dLinkedLibrary-79` — S18's credential rule, narrowed at rev-6 to GitLab's `secrets:` and `id_tokens:` keys, and AC14's plants, which unit 79 extends to every block applying to a job, file-level ones included (id 36 of the spec audit of units 65 to 74)
- **hands-off** `TOOL-dLinkedLibrary-80` — S14's duplicate refusal and S21's pointer, built here; S16's copies and constants, now unit 64 rev-7 S13's; and S4's header, S7 and S8's pidfile checks, S23's render and S24's re-observation, held at `040f241b8`; unit 80's re-alignment re-reads each (ids 1, 11, 27, 2, 10, 26, 28, 40, 21, 43, 42, 4, 7, 17, 8 of the spec audit of units 65 to 74)
- **hands-off** `TOOL-dLinkedLibrary-86` — AC12's population, which unit 64 rev-7 S13 and AC10 now grade over `-- tools skills`, so this pass writes no amendment line and unit 86's S19 reads 64's ledger (id 4 of the spec audit of units 75 to 80)

## 4. Design

### Evidence

Each probe ran at `040f241b8`.

- S14: `tools/memory-tree/reuse_entries.py#run_propose` builds the record name from today's date and
  `--unit`, and its one duplicate test is that name's existence, so a re-file on another day or under
  another unit writes a second live proposal. The fixture's stub edit tool answers `propose add`, so the
  plant reaches the refusal although gov's own instruction layer refuses under
  `tools/memory-tree/reuse_entries.py#ASK_F1`.
- S18: `tools/memory-tree/adopt_program.py#read_ci_jobs` over a GitLab job whose script runs
  `./release.sh`, keyed `id_tokens:` in one tree and `secrets:` in another, read both jobs importable;
  over an Azure job whose step maps `NUGET_TOKEN: $(NugetToken)` under `env:` it read
  `unreadable credentials nugettoken` (this revision's probe), so the `env:` half holds.
- S21: `grep -n 'cp -r' WIRE-INTO-PROJECT.md` lists memory-tree, drift-audit, process-monitor,
  codebase-map, memory-recall, lexicon and branch-reconcile, and no run-gates step;
  `grep -n "cp -r" tools/run-gates/kit.toml` prints the SCOPE paragraph's line.
- S26: `BUILD_SLUG_RE.fullmatch` refuses `dLinkedLibrary` followed by a newline where `match` admits it,
  and `tools/memory-tree/id_grammar.py#parse_id_parts` raises `ValueError` on `TOOL-dLinkedLibrary-64`
  followed by a newline (this revision's probe), so 64 rev-7 S14's design refuses both; no plant of 64's
  AC11 stages either value.

### Files touched (estimate)

- `tools/memory-tree/reuse_entries.py`: S14 and its plant
- `tools/memory-tree/adopt_program.py`, `help/adopt.md`: S18 and its plant
- `tools/run-gates/kit.toml`: S21
- `tools/codebase-map/dossier_move.py`: S26's plant values
- `memory/map/generated/symbols.json`: re-rendered where a row adds a function
- the version constant of each kit whose shipped bytes move, with its marker
- this unit's acceptance ledger under `memory/builds/dLinkedLibrary/build/`: every row, the held lines
  included

### Alternatives rejected

- **One unit per finding.** The M4 section cited in §1 forbids it.
- **Folding each item into its unit's spec.** The owner's 2026-10-05 ruling promotes every minor and folds
  none.
- **S26 on rev-5's `id_value_re` copy.** Unit 64 rev-7 §8 F3 rejects the copy; the plant reads the
  validation 64 builds on the slug grammar.

## 5. Production-readiness checklist

- security — S18 refuses a job whose credentials the census cannot read; S26 stages two CLI values at a
  path join's guard; S14 refuses a duplicate live proposal.
- perf / scale — S14 reads the build's proposal records once per `propose`, a folder scan.
- error / empty / loading states — S14 names the live record it refuses on.
- observability — each refusal names its record, key or value.
- risks — S14 refuses a deliberate re-file until the earlier record carries a disposition.
- testing — AC10, AC14 and AC22 by plant, AC17 by grep.
- migration — none: no row rewrites a record or a tag.
- user docs — `help/adopt.md`, S18.

## 6. Acceptance criteria

- **AC10** — When `python tools/memory-tree/reuse_entries.py --fixture --plant refile-later-date` runs, its
  scratch build holds a live proposal record for part `alpha.1` dated the day before and filed under
  another unit id, and `propose` of `alpha.1` exits 2 naming that record and writing nothing; with a
  `- **Disposition:**` line appended to the earlier record the same call writes its record; the run prints
  `PASS`.
  Red when: a re-file on another date or under another unit writes a second live proposal.
- **AC14** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs, the GitLab
  job keyed `id_tokens:` reads `refused: unreadable credentials id_tokens` and the one keyed `secrets:`
  reads `refused: unreadable credentials secrets`, every other plant job keeps its expected state, and the
  run prints `held`.
  Red when: a credential delivered through a job key reads `importable`, as both did in this revision's
  probe.
- **AC17** — When `grep -n "cp -r" tools/run-gates/kit.toml` runs it prints nothing, and
  `grep -n '^#.*run-gates\.test\.sh' tools/run-gates/kit.toml` prints the SCOPE paragraph's pointer line.
  Red when: the descriptor cites a runbook step `WIRE-INTO-PROJECT.md` does not hold.
- **AC22** — When `python tools/codebase-map/dossier_move.py --fixture --plant bad-values` runs, a `--build`
  value and a `--unit` value each ending in a newline exit 2 naming the value, the scratch tree's files
  unchanged, and the run prints `PASS`.
  Red when: a trailing newline passes validation, as a `$`-anchored `match` admits it.
  fixture: the plant is unit 64's, written by its pass; absent until that pass lands.

## 7. Gates

`adopt program selftest` · `annotations selftest` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates adopter e2e` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `codebase-map coverage + freshness` · `kit version markers` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `unattended-build self-test`

New arm: tools/memory-tree/reuse_entries.py · covers AC10 · the `refile-later-date` plant, its failing case staged by `run_propose`'s record-name test alone · none
New arm: tools/memory-tree/adopt_program.py · covers AC14 · the `id_tokens:` and `secrets:` jobs of the `ci-census` plant, their failing case staged by unit 63's variable-reference read alone · none
New arm: tools/codebase-map/selftest.py · covers AC22 · the newline values of the `bad-values` plant, their failing case staged by `BUILD_SLUG_RE.match` in place of `fullmatch` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses
  the repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How does `down` meet a conf that appeared after `up` (S12)?** Options: (a) the step leaves a
  `null`-before, `null`-after entry out of the paths its `down` restores; (b) `up` does not image an absent
  conf; (c) an ask to dSafePassage to change the generic down. (b) fails S11 and S29 (veto 1); (c) leaves
  the rollback refusing until another build lands. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  the most feature-rich survivor; it discards no later edit, the purpose TOOL-dSafePassage-1 §4 states for
  its refusal. widens: none · relaxes: none. At rev-6 the fork has no subject: S11, S12 and S29 go with
  unit 57 and unit 58 (§2).
- **F3 — S26 now that unit 64 rev-7 §8 F3 rejects the `id_value_re` copy it built on?** Options: (a)
  rewrite S26 onto 64 rev-7 S14's seam, the `bad-values` plant gaining a newline value per flag; (b) drop
  S26 and AC22, since 64 rev-7 S14 names `fullmatch` and `parse_id_parts`, both of which refuse the
  value. (b) leaves the finding's defect staged by no arm, while 64's AC11 plants only `..` and a
  separator, so a `match` its pass writes reads green. RESOLVED (agent, 2026-12-13, delegated): (a), the
  most feature-rich option; it adds two values to a plant and no implementation.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — A row whose finding the built code closes, but whose regression guard no unit built: build the
  guard, or hold the row?** It governs S8's distinct pidfile message, S10's `tree-kill-names-bound` case,
  S19's porcelain assertion and S28's line-number listing with its suite arm. Options: (a) hold each row
  and build no guard; (b) build each guard here. In each case the cause the finding names is gone from the
  code §2 cites, the interpreter named by path, `signal` imported by every host, output through a
  `TemporaryFile`, a message naming both causes, so (b) re-observes a defect with no code left to carry
  it; the charter's yagni rule and §3's non-goal of a gate per left-shift veto it. S26 differs: its
  validation is unbuilt, so its plant observes code that does not yet exist. RESOLVED (agent, 2026-12-13,
  delegated): (a), the one surviving option.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 54 to 64, 19 MEDIUM and 10
  LOW findings batched in one unit.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-75, TOOL-dLinkedLibrary-79, TOOL-dLinkedLibrary-80, promoted from the spec
  audit of units 65 to 74; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-86, promoted from the spec
  audit of units 75 to 80; nothing else moved.
- rev-4 · 2026-10-28 · §2 S26 · §6 AC22 · §10 · re-grounded on TOOL-dGroundRules-1 §4 and
  PLAY-dOrderedCharter-7 §4, by the cross-check record
  `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck`, row 85: S26's `fullmatch` runs on the
  inline `id_value_re` copy of `SLUG_RE` and `GRANT_ID_RE` that `TOOL-dLinkedLibrary-64` S14, revised
  with it, carries under a parity row, and AC22 reds an import of `backlog.py`.
- rev-5 · 2026-12-03 · §7 · the leg line gains `spawn-guard self-test` and `unattended-build self-test`, whose guard `tools/roles/roles_lib.py` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-6 · 2026-12-13 · §1, §2 S1 to S29, §3 and its Edges, §4, §5, §6 AC1 to AC24, §7, §8 F2 noted and F3,
  F4 added and resolved, §10 · re-aligned at `040f241b8` by the brief
  2026-12-13-prompt-TOOL-dLinkedLibrary-74-rev6-brief. R1: of the rows completing the WONTDO units 54, 56,
  57, 58, 59, 66 and 68, S2, S3, S5, S6, S11, S12, S15, S17, S27 and S29 go with their unit, S1, S4 and S28
  are held by units 55 and 43, and S25 is held for `run_tree_kill_py` alone. R2: of the rows completing the
  CLOSED units 19, 55, 60, 61, 63, 65 and 67, S7 to S10, S19, S20, S24 and S25 hold, S9 and S25 re-cited
  to `tools/lib/run_tree_kill.py`'s block; S14 stays, and S18 stays narrowed to GitLab's `secrets:` and
  `id_tokens:` keys. R3: S13 and S22 are held and S16 moves to unit 64 rev-7 S13; S26 and AC22 are
  rewritten onto 64 rev-7 S14's seam by F3, the backlog-import half gone. R4: S21 stays; S23 holds.
  Four rows stay to build: S14, S18, S21 and S26, observed by AC10, AC14, AC17 and AC22; F4 holds the
  rows whose guard re-observes a closed defect. Edges re-worded in place, no bullet added or lost, so no
  sibling's mirror moved.

## 10. Reuse audit

No reuse scout record names this unit, so the seams below are this revision's reading of the code, and no
existing seam fits beyond them: S14 extends `tools/memory-tree/reuse_entries.py#run_propose`'s duplicate
test, reading `tools/memory-tree/reuse_entries.py#read_disposition` and the title
`tools/memory-tree/reuse_entries.py#render_proposal_record` writes; S18 extends
`tools/memory-tree/adopt_program.py#read_ci_jobs` and its `ci-census` plant; S21 edits a comment in place;
S26 adds values to the `bad-values` plant unit 64 rev-7 S14 writes. No row mints a second implementation of
any.

Recall terms used: `python tools/memory-recall/query.py "how does a promoted high finding of a spec audit repair a unit at the next order step" --terms "spec-audit promoted high finding repairs order staged break conf reader row grammar census indirection"`
