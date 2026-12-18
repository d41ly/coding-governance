# TOOL-dLinkedLibrary-80 — the spec audit of units 65 to 74: its medium and low findings, batched

**Status:** CLOSED · rev-5 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 32 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-80-deviation-801.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-80-deviation-801.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-80-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-80-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-80-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-80-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-80-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-80-2-spec-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dLinkedLibrary-80-rev4-brief.md](../prompts/2026-12-13-prompt-TOOL-dLinkedLibrary-80-rev4-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-80-3-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-80-4-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-4-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-80-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-79 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->


## 1. Goal

The spec audit of units 65 to 74
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md`) confirmed
24 MEDIUM and 6 LOW findings (PINNED by that record).
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes them into
one batch unit, and this is it; each finding is its own scope row by report id, S1 to S30.

**Rows left to build at rev-5.** Rev-4 re-read every row against the run head `4594a443c`, after units 66
and 68 went WONTDO, units 64, 67, 69, 70, 71 and 72 closed, and unit 74 moved to its rev-6 contract.
Rev-5 re-read the six rows rev-4 kept against the run head `7834c75f9`, after unit 75 retired WONTDO at
rev-3 and unit 74 closed. Three rows stay to build: S11, S19 and S20, each observed by its criterion in
§6. S5 and S6 are held: AC3's predicate prints nothing at the head and reds its scratch plant, with no
pass of unit 75 to wait on. S14 is held: unit 74's built compare already admits a part whose name
prefixes a live part's (§8 F4). The other twenty-seven rows are held by the built tree or by a sibling's
own criterion, or went with a WONTDO unit, and §2's table names which for each (all counts DERIVED from
§2).

One unit and not two: the three rows write one suite, one govkit step and the acceptance ledger, each a
few lines, and no split by `doc.build-method#m6-passes-commits-parallelism` leaves a write set worth a
pass of its own.

## 2. Scope (IN)

Each row of rev-3, re-read at `4594a443c` by rev-4's probes, and the six rows rev-4 kept, S5, S6, S11,
S14, S19 and S20, re-read at `7834c75f9` by rev-5's (§4 Evidence). A row that does not stay is NOT
OBSERVED here and carries no criterion: its pass writes nothing for it, and the pass's acceptance ledger
copies its line. **Rows that stay to build: S11, S19 and S20.**

| Row | Id | Verdict | Evidence |
|---|---|---|---|
| S1 | 1 | held by unit 64 | Unit 64 rev-7 S13 took the population `git grep -l '^# >>> region_py' -- tools skills`, and its ledger's AC10 line exec'd every listed copy. AC1 has no row. |
| S2 | 11 | held by unit 64 | The same pathspec leaves `memory/` out: the unscoped grep lists the unit 18 spec and four prompt records, the scoped one lists none of them. |
| S3 | 27 | held by unit 64 | Unit 64 built the refusal on `tools/lib/region.py#set_region`, not `splice_region`: each copy's `set_region` raised `RegionError` under the rule `body` over `<open>x` (its ledger, AC10). |
| S4 | 2 | held by the lander | No unit pass moves a version: `tools/push-main.sh@a997008885a5:27` mints at the landing through `tools/govkit/govkit.py#cmd_mint`, so a branch owes no bump. AC2 has no row. |
| S5 | 12 | held at `7834c75f9` | Unit 75 is WONTDO at rev-3 (its §8 F2), so no pass of it runs. Its predicate, AC3's, re-run at the head over `tools` and `memory/map` prints nothing, and `git ls-files memory/map` lists no `.reuse.toml` part, so no tag is left to rewrite. AC3's first half is green; S5 has no row. |
| S6 | 41 | held at `7834c75f9` | Over a scratch repository planting `unit.reuse.run-gates-2` and `unit.reuse.run-gates.2` under `tools`, the predicate printed the first line only, so its red is seen at this revision, not assumed from 75's. AC3's second half is green; AC3 has no row. |
| S7 | 10 | held | Unit 74 rev-6 holds its S23 and runs no render, so no mode-less command is left to correct; §7 keeps `codebase-map coverage + freshness`, which reds a stale render. AC4 has no row. |
| S8 | 26 | held | The same: §4's Files touched names `symbols.json` where a row adds a function, and no rev-4 row is designed to. |
| S9 | 28 | held by the lander | `tools/govkit/govkit.py#cmd_mint` moves every carrier of a minted value through `tools/govkit/govkit.py#write_version_carriers`. AC5 has no row. |
| S10 | 40 | goes with unit 74's held rows | Unit 74 rev-6 declares no arm in `tools/check-microformats.test.sh` or `tools/run-gates/run-gates.test.sh`, so no floor owes a rise. AC6 has no row. |
| S11 | 22 | stays | Built below (§8 F3). `git grep -n symtable -- tools` prints nothing at `7834c75f9`, so AC7 is red. |
| S12 | 21 | held by unit 67 | Unit 74 rev-6 holds its S7: the observed run is headed by `tools/memory-tree/gotchas.py#resolve_observed_argv`'s resolved bash, so no grandchild runs in another namespace (§8 F3). AC8 has no row. |
| S13 | 43 | held by unit 67 | Unit 74 rev-6 holds its S8 the same way; a missing pidfile fails the case's `read(pidfile)` as an exception, never a pass (§8 F3). AC9 has no row. |
| S14 | 42 | held by unit 74 | Unit 74, CLOSED, built S14 at `2cfe50f11`: `tools/memory-tree/reuse_entries.py#run_propose` refuses only on a title line ending `re.escape(name)` at `$`, a whole-part compare. In the tree the `refile-later-date` plant writes, retitled to a live `alpha.12`, `propose` of `alpha.1` exited 0 and wrote its record (§8 F4). AC10 has no row. |
| S15 | 4 | held | `memory/map/generated/symbols.json` lists `resolve_observed_argv` under `tools/memory-tree/gotchas.py`. AC11 has no row. |
| S16 | 15 | held by unit 67 | `tools/memory-tree/gotchas.py#resolve_observed_argv` catches `mod.Problem`, the class `tools/memory-tree/corpus_ids.py#resolve_bash` raises, and unit 67's ledger AC1 read an unusable `GOV_BASH` as `unobservable` with that text (§8 F3). AC12 has no row. |
| S17 | 37 | held by unit 67 | The same ledger line observes S17's path; its regression case is §8 F3's. |
| S18 | 20 | held | The third resolution rule is gone: `tools/memory-tree/corpus_ids.py#resolve_bash` and `tools/govkit/upgrade_steps.py#resolve_bash` both run a copy of the `resolve_bash_py` block (`tools/lib/resolve_bash.py#scan_bash`), and `tools/govkit/upgrade_steps.py#resolve_shell_argv` now refuses where rev-3 said it returned the argv unchanged. AC13 has no row (§8 F2). |
| S19 | 14 | stays, re-cited | Built below, on `tools/govkit/steps/retire_reuse_lookup.py#read_map_cli_line`, which unit 70 S2 lifted out of `read_map_cli`; at `7834c75f9` it still strips line 1's BOM, so AC14 is red. |
| S20 | 38 | stays | Built below; AC14's bash half is re-measured at `7834c75f9` (§4). |
| S21 | 13 | held by unit 55 | Unit 66 is WONTDO, superseded by unit 55 rev-3, whose arm drops every line naming the source path before it greps `region` (`tools/check-microformats.test.sh@9257c2dc603b:246`), and unit 65's case reads `region_sh block is absent` (:252). AC15 has no row. |
| S22 | 23 | held by unit 55 | The arm writes one copy, the awk strip step at :240-244, and no inserted-line copy. AC16 has no row. |
| S23 | 24 | goes with unit 68 | Unit 68's row-grammar read of `derive_log_departures` is never built; `tools/memory-tree/decision_rubric.py` already reads `row_grammar.derive_row_re` at the call, and its one pattern is a ruling's. AC17 has no row. |
| S24 | 39 | goes with unit 68 | `git grep -l 'derive_log_departures\|log-diff' -- tools` prints nothing, so no call into `row_grammar` exists to catch. AC18 has no row. |
| S25 | 6 | held by unit 55 | The arm's comment (:225-228) says it observes exit 2 with a line only an absent reader prints, the source line's error excluded. AC19 has no row. |
| S26 | 7 | goes with unit 74's held S4 | Unit 74 rev-6 holds S4 on unit 43's header (`tools/check-microformats.sh@c4bb01b2f8d7:29`) and keeps no AC2, so no criterion reads the phrase. AC20 has no row. |
| S27 | 17 | goes with unit 74's held S4 | The same. |
| S28 | 8 | held | Unit 74 rev-6 AC17 reads its pointer with `^#`, anchored on a comment line. Its S24 is held, and the staged red cannot move: `run_command` writes output to a file, so a copy calling `proc.kill()` returned `TIMEOUT` in about 1 s too (DERIVED, this revision's probe). AC21 and AC22 have no row. |
| S29 | 3 | held by unit 64 | Unit 64's ledger S6 line: its pass landed no `resolve_bash` call, the one product call sitting in `tools/memory-tree/gotchas.py#resolve_observed_argv`. AC23 has no row. |
| S30 | 16 | held by units 71 and 72 | `grep -c` over `help/adopt.md` prints 1 for each of AC24's six tokens (DERIVED), written by unit 71's `a1722d0d2` and unit 72's `b485c5a2a`, not by unit 63. AC24 has no row. |

- **S11** — id 22, M7. The inline-parity loop (`tools/lib/resolve-python.test.sh@ea643db99e4e:666`, over
  the rows at :461) gains a free-name arm: for every `*.py` file holding a block of a parity row, the
  canonical included, it reads each block with Python's `symtable` and reds on any name the block
  references at global scope that neither the block binds, the host binds at module level, nor `builtins`
  holds, naming the row, file and name. A host with a star import is red, named, never passed. Observed by
  AC7.
- **S19** — id 14, M14. `tools/govkit/steps/retire_reuse_lookup.py#read_map_cli_line` strips no BOM: line 1
  reaches `tools/govkit/govkit.py#parse_conf_assignment` with its BOM, so a BOM-led first-line assignment
  assigns nothing, as bash assigns nothing and as `tools/govkit/steps/inherited_red.py` already reads it.
  `read_map_cli` and `render_conf` read the line through it, so a BOM-led lookup value is neither
  witnessed nor re-pointed, and the docstring's BOM clause is rewritten to say so. Observed by AC14.
- **S20** — id 38, M14. Every input variant of unit 69's AC1 is compared with bash's output on the same
  bytes: a BOM before a first-line assignment reads `None` where bash leaves `MAP_CLI` unset, and a BOM
  before a comment leaves later lines read. The CRLF parity is recorded as measured, on node d's bash 5.3.9
  and on GNU bash 5.3.15 (x86_64-pc-cygwin) on 2026-12-13 and again on 2026-12-14 (PINNED), each
  reading a line without its CR, and claimed for no other bash. Observed by AC14.

## 3. Non-goals (OUT)

- The HIGH findings of the same audit: units 75 to 79, one per id.
- Re-opening any unit's design: each row corrects the built code or a criterion's observation, or records
  where the finding lands.
- A gate per left-shift the report proposes: every row lands on an existing arm, plant or reader, the
  free-name arm of S11 excepted, which is M7's own fix.
- Any row §2 names held or gone: its pass writes nothing for it.
- Unit 74's duplicate refusal itself, built by its S14, and a prefix tip on its `refile-later-date` plant
  (§8 F4).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-74` — S14's duplicate refusal and its `refile-later-date` plant, built at `2cfe50f11`, which hold S14; S16's copies and constants, now unit 64 rev-7 S13's, and S4's header, S7 and S8's pidfile checks, S21's pointer, S23's render and S24's re-observation, held at `4594a443c`, so S1 to S4, S7 to S10, S12 to S15 and S26 to S28 are held or go (ids 1, 11, 27, 2, 10, 26, 28, 40, 21, 43, 42, 4, 7, 17, 8)
- **consumes-from** `TOOL-dLinkedLibrary-75` — the hyphen-admitting predicate its §2 S1 spells, which unit 75, WONTDO at rev-3, runs no pass of; green at `7834c75f9` over the tree and a scratch plant, so S5 and S6 are held (ids 12, 41)
- **consumes-from** `TOOL-dLinkedLibrary-66` — the stripped-block arm, its assertion and its comment, which unit 55 rev-3 carries, so S21, S22 and S25 are held (ids 13, 23, 6)
- **consumes-from** `TOOL-dLinkedLibrary-67` — `resolve_observed_argv` and the `observe-tree-hang` plant, which hold S12, S13, S16, S17 and S29; S18 is held by the one `resolve_bash_py` rule (ids 43, 15, 37, 20, 3)
- **consumes-from** `TOOL-dLinkedLibrary-68` — the row-grammar read of `derive_log_departures` and the `log-diff` plant, never built, so S23 and S24 go with 68 (ids 24, 39)
- **consumes-from** `TOOL-dLinkedLibrary-69` — `read_map_cli` and AC1's variants, read through unit 70's `read_map_cli_line`, which S19 and S20 correct (ids 14, 38)
- **consumes-from** `TOOL-dLinkedLibrary-71` — S5's page paragraph, which holds S30 (id 16)
- **consumes-from** `TOOL-dLinkedLibrary-72` — S5's page paragraph, which holds S30 (id 16)
- **consumes-from** `TOOL-dLinkedLibrary-64` — S6's `--observe` resolution and S13's `set_region` population, which hold S29 and S1 to S3 (ids 3, 1, 11, 27)
- **hands-off** `TOOL-dLinkedLibrary-86` — S1, S4, S9 to S12, S23, S28 and S30 with their criteria, and §10's recall line, which unit 86 corrects; at rev-4 and rev-5 only S11 and §10 stay to build here, the rest held or gone (ids 2, 16, 22, 40, 3, 4, 18, 6, 12, 14, 15, 39, 26, 27, 10, 28, 41, 23, 11 of the spec audit of units 75 to 80)

## 4. Design

### Evidence

Rev-5's probes ran on 2026-12-14 at `7834c75f9`:

- S5, S6: unit 75's predicate over `tools memory/map` printed nothing (exit 1), and `git ls-files
  memory/map` lists no `.reuse.toml` part; in a scratch repository under the session scratch directory,
  planting both tags under `tools`, it printed `tools/t:1:unit.reuse.run-gates-2` alone.
- S11: `git grep -n symtable -- tools` prints nothing; the loop and the rows S11 cites are unmoved
  (`tools/lib/resolve-python.test.sh` is still blob `ea643db99e4e`).
- S14: a scratch script built the tree `tools/memory-tree/reuse_entries.py#write_reuse_fixture` writes
  for `refile-later-date`, retitled its live record from `alpha.1` to `alpha.12`, and called
  `tools/memory-tree/reuse_entries.py#run_propose` for `alpha.1`: exit 0, two proposal records. The plant
  itself prints `PASS`.
- S19, S20: over AC14's three inputs `read_map_cli` returned `x.py`, `x.py` and `x.py`, and GNU bash
  5.3.15 (x86_64-pc-cygwin) printed `UNSET`, `x.py` and `x.py` (PINNED, this revision's probe).

Rev-4's probes ran on 2026-12-13 at `b9314566b`, whose `tools`, `skills` and `help` trees differ from
`4594a443c` in `tools/memory-tree/README.md` alone (DERIVED, `git diff --stat`); their S5, S6 and S14
lines are replaced by rev-5's above.

- S1 to S3: `git grep -l '^# >>> region_py' -- tools skills` lists the canonical `tools/lib/region.py` and
  eight copies (DERIVED), the unit 64 ledger's population; the unscoped grep adds only records under
  `memory/builds/`.
- S4, S9: unit 64's pass changed `region_py` copies in six kits and moved no version constant
  (DERIVED, `git diff 040f241b8 94d659a85`); the push-main comment cited in §2 says a branch owes no bump.
- S11: no `symtable` read exists under `tools`. A scratch read over every tracked `*.py` holding a block of
  a Python parity row read 205 blocks and named no unbound name (DERIVED, this revision's probe); over a
  scratch copy of `gotchas.py` with `import signal` deleted it named `signal` and `run_tree_kill_py`.
- S12, S13: the case's `read_pid_alive` reads the pid as a `tasklist` token
  (`tools/memory-tree/gotchas.py@d31ba7654a75:2181`), so a colliding foreign pid reads alive and reds the
  case; no namespace is left in which a live grandchild reads dead.
- S19, S20: `read_map_cli` over `\xef\xbb\xbfMAP_CLI="x.py"` returned `x.py` where bash 5.3.15 left
  `MAP_CLI` unset; a BOM before a comment line and CRLF line ends both read `x.py` under bash and the step
  alike (this revision's probe).
- S28: a scratch copy of `tools/run-gates/regen.py` with its `run_tree_kill(proc)` call replaced by
  `proc.kill()` returned `TIMEOUT` over `bash -c "sleep 5 & wait"` with a bound of 1, as the unmodified
  copy did, because `tools/run-gates/regen.py#run_command` hands `Popen` a `TemporaryFile`.

### Files touched (estimate)

- `tools/lib/resolve-python.test.sh`: S11
- `tools/govkit/steps/retire_reuse_lookup.py`: S19
- `memory/map/generated/symbols.json`: re-rendered where a row adds a function
- this unit's acceptance ledger under `memory/builds/dLinkedLibrary/build/`: every row, the held lines
  included, and S20's measured parity

### Alternatives rejected

- **One unit per finding.** The M4 section cited in §1 forbids it.
- **Folding each item into its unit's spec.** The owner's 2026-10-05 ruling promotes every minor and folds
  none.
- **S19 by refusing a BOM-led conf with exit 1.** Unit 69 exists to read `MAP_CLI` the way bash reads it;
  a refusal is a third reading neither bash nor the kit gives.
- **S11 by a gotchas-only case.** It guards one block in one host; the class is every Python copy of
  every row.
- **S14 as a prefix tip on unit 74's plant.** Rev-4 picked it while 74 was unbuilt; its built compare
  carries no prefix match to stage, so §8 F4 holds the row.

## 5. Production-readiness checklist

- security — S19 stops the witness grading a value the kit never sees.
- perf / scale — S11 adds one `symtable` read per Python copy of a parity row to the resolver suite.
- error / empty / loading states — S11 names a star-import host rather than passing it.
- observability — S11 names the row, file and name.
- risks — S11 can red a host that binds a name dynamically; such a host is named, and the fix is an
  explicit binding. S19 leaves a BOM-led lookup value un-re-pointed, as bash never reads it.
- testing — AC7 by suite arm and scratch copy, AC14 by probe against bash.
- migration — N/A: no row moves stored data.
- user docs — N/A: no row changes a page under `help/`.

## 6. Acceptance criteria

- **AC7** — When the free-name read S11 adds is run by hand with `python -I` over every `*.py` file holding
  a parity row's block, it names no unbound name; over a scratch copy of `gotchas.py` with its `import
  signal` deleted, it names `signal` and the `run_tree_kill_py` row.
  Red when: a block's free name is unbound in any Python host.
- **AC14** — When `python -I -c` loads `tools/govkit/steps/retire_reuse_lookup.py` by its path and calls
  `read_map_cli` on a BOM before `MAP_CLI="x.py"`, on a BOM before a comment line and that assignment,
  and on the assignment with CRLF, it returns `None`, `x.py` and `x.py`, and `bash -c '. <file>; printf
  %s "${MAP_CLI-UNSET}"'` prints `UNSET`, `x.py` and `x.py` for the same bytes under `%TEMP%/rl80`.
  Red when: a BOM-led first-line assignment reads as assigned, as it did in this revision's probe, or any
  result differs from bash's.

## 7. Gates

`python resolver (behaviour + inline parity + idiom ban)` · `build-index selftest` · `recall floor` · `recall floor arms` · `codebase-map coverage + freshness` · `codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `kit version markers` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/lib/resolve-python.test.sh · covers AC7 · the free-name read over every Python copy of every parity row, the failing case staged by deleting `import signal` from a copy of gotchas.py · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — How does S18 close the third-resolver record (id 20)?** Options: (a) `gotchas.py` carries the
  canonical `resolve_bash_py` block inline, graded by its parity row, in place of `corpus_ids.resolve_bash`;
  (b) the resolver keeps 67's `corpus_ids.resolve_bash` and its docstring names the two resolvers it
  mirrors and `TOOL-dSettledRoster-6`, so the ask's convergence finds this caller by `git grep`. (a)
  reverses 67 §4's rejection of a second resolution rule in the memory-tree kit, which §3 above keeps out
  (veto 1), and its fall-through on an unusable `GOV_BASH` drops S17's named failure. RESOLVED (agent,
  2026-10-27, delegated): (a) is out and (b) is picked, rung 3, the most feature-rich survivor; the
  probe's strength stays `TOOL-dSettledRoster-6`'s to converge for every caller at once. widens: none ·
  relaxes: none. At rev-4 the fork has no subject: both resolvers run the one `resolve_bash_py` rule, so
  S18 is held (§2).
- **F3 — A row whose finding the built code closes, but whose regression guard no unit built: build the
  guard, or hold the row?** It governs S12's image read, S13's identity twin and pidfile wait, S16's catch
  and S17's `observe-no-bash` case, and S28's staged kill; S11 is the case that differs. Options: (a) hold
  each of those rows and build no guard, and build S11's free-name arm; (b) build each guard here as well.
  In each held case the cause the finding names is gone from the code §2 cites: no namespace hides a
  grandchild, the catch names the sibling's class, output goes through a `TemporaryFile`. So (b)
  re-observes a defect with no code left to carry it, and the charter's yagni rule and §3's non-goal of a
  gate per left-shift veto it, as unit 74 rev-6 §8 F4 vetoed the same guards. S11 differs: its population
  is every Python copy of every parity row, which grows each time a block is inlined, and no arm reads a
  copy's free names; holding it leaves the class ungated, which the charter's class rule vetoes.
  RESOLVED (agent, 2026-12-13, delegated): (a), the one surviving option.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — S14 now that unit 74 rev-6 S14 compares the part read from the title?** Options: (a) rewrite S14
  as a tip of 74's `refile-later-date` plant, a live `alpha.12` beside a proposed `alpha.1`; (b) drop S14
  and AC10, since 74's compare is equality. (b) leaves the finding's defect, a prefix match, staged by no
  arm, while 74's AC10 plants only a same-part re-file. RESOLVED (agent, 2026-12-13, delegated): (a), the
  most feature-rich option; it adds one tip to a plant and no implementation.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none.
  At rev-5 the fork has no subject: (a) was picked while 74 was unbuilt, against a prefix test its pass
  might write. Unit 74 closed at `7834c75f9` with `tools/memory-tree/reuse_entries.py#run_propose`
  comparing the whole part, `$`-anchored, and §4's rev-5 probe saw `alpha.1` written beside a live
  `alpha.12`, so AC10's tip is green at the head and the brief's rule gives S14 no row. A tip now would
  guard a compare no code carries, which F3's reasoning and unit 75 §8 F2 (b) veto for the same reason.

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 65 to 74, 24 MEDIUM and 6 LOW
  findings batched in one unit.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-86, promoted from the spec
  audit of units 75 to 80; nothing else moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `spawn-guard self-test`, whose guard `tools/roles/roles_lib.py` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-13 · §1, §2 S1 to S30, §3 and its Edges, §4, §5, §6 AC1 to AC24, §7, §8 F2 noted and F3,
  F4 added and resolved, §10 · re-aligned at `4594a443c` by the brief
  2026-12-13-prompt-TOOL-dLinkedLibrary-80-rev4-brief. R1: of the rows completing the WONTDO units 66 and
  68, S21, S22 and S25 are held by unit 55 rev-3's arm, and S23 and S24 go with 68. R2: against unit 74
  rev-6's hands-off bullet, S1 to S3 are held by unit 64 rev-7 S13, S7, S8, S10, S12, S13, S15 and S26 to
  S28 are held or go with 74's held rows, and S14 stays, rewritten onto 74 rev-6 S14 by F4. R3: S1 to S3
  and S29 are held by unit 64, S16 to S18 by unit 67 and the one `resolve_bash_py` rule, S30 by units 71
  and 72, and S19 and S20 stay, re-cited to unit 70's `read_map_cli_line`. R4: S5 and S6 stay contingent
  on unit 75 rev-2, the writers narrowed to 75. R5: S4 and S9 are held by the lander's mint, and S11
  stays by F3. R6: Edges re-worded in place, no bullet added or lost, so no sibling's mirror moved. Six
  rows stay to build: S5, S6, S11, S14, S19 and S20, observed by AC3, AC7, AC10 and AC14.
- rev-5 · 2026-12-14 · §1, §2 S5, S6, S11, S14, S19, S20, §3 and its Edges, §4, §5, §6 AC3 and AC10
  dropped, §7, §8 F4 noted, §10 · re-read at `7834c75f9` by the brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-80-rev5-brief. R1: unit 75 is WONTDO at rev-3, so no pass waits;
  its predicate prints nothing over `tools` and `memory/map` and reds a scratch plant, AC3 is green, and
  S5 and S6 are held; the consumes-from-75 bullet drops its scratch plant. R2: unit 74 is CLOSED and its
  built compare admits `alpha.1` beside a live `alpha.12`, AC10 is green, and S14 is held (F4 noted); the
  `refile-later-date` New arm goes. R3: S11 (no `symtable` read under `tools`), S19 and S20
  (`read_map_cli` still reads `x.py` where bash leaves `MAP_CLI` unset) stay, AC7 and AC14 red; unit 86's
  consumes-from-80 bullet still reads true, naming rows of which only S11 and §10 build here, as at rev-4.
  Mirror moved: unit 75's hands-off-80 bullet and its Goal and Scope lines say unit 80 re-runs the predicate at
  its tip, which no row of this unit now does. Three rows stay to build: S11, S19 and S20, observed by
  AC7 and AC14; the unit does not retire.

## 10. Reuse audit

No reuse scout record names this unit, and the recall query below returned no record (this revision's run), so the seams below are this revision's reading of the code, and no
existing seam fits beyond them: S11 extends the parity loop of `tools/lib/resolve-python.test.sh` with
Python's `symtable`; S19 edits
`tools/govkit/steps/retire_reuse_lookup.py#read_map_cli_line` in place, taking the BOM reading
`tools/govkit/steps/inherited_red.py` already gives; S20 records a measurement. No row mints a second
implementation of any.

Recall terms used: `python tools/memory-recall/query.py "how does a conf reader match what bash leaves set when a line opens with a byte order mark" --terms "bash parity conf reader BOM first line assignment MAP_CLI sourced unset inline block free name host binds"`
