# TOOL-dLinkedLibrary-86 — the spec audit of units 75 to 80: its medium and low findings, batched

**Status:** CLOSED · rev-4 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 33 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-86-deviation-861.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-86-deviation-861.md) | deviation | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-86-promoted-fix-return.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-86-promoted-fix-return.md) | research | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-86-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-86-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-86-1-spec-writer.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-86-1-spec-writer.md) | journal | TOOL-dLinkedLibrary-1 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-86-promoted-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-86-promoted-fix-brief.md) | research | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-86-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-86-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-86-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-86-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-86-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-86-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-86-rev4-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-86-rev4-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 75 to 80
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md`) confirmed
22 MEDIUM and 10 LOW findings (PINNED by that record).
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes them into
one batch unit, and this is it; each finding is its own scope row by report id, S1 to S32.

**Rows left to build at rev-4.** Rev-4 re-read every row against the run head `8b3b39a6c`, where every
unit this one repairs is CLOSED or WONTDO: unit 75 retired WONTDO at its rev-3, unit 80 closed at its
rev-5 having built only its S11, S19 and S20, and units 64, 74, 76 to 79, 84 and 85 are CLOSED. Four
rows stay to build: S3, S9's page half, S24 and S25, observed by AC3, AC4, AC9 and AC21. The other rows
are held by the built tree, go with a row their repaired unit held or never built, or go with unit 75,
and §2's table names which for each (all counts DERIVED from §2). The unit does not retire.

One unit and not two: the rows write one nested reader in `tools/memory-tree/adopt_program.py`, two
sentences on `help/adopt.md` and one arm of `tools/lib/resolve-python.test.sh`, each a few lines, and no
split by `doc.build-method#m6-passes-commits-parallelism` leaves a write set worth a pass of its own.

## 2. Scope (IN)

Each row of rev-3, re-read at `8b3b39a6c` by rev-4's probes (§4 Evidence). A row that does not stay is
NOT OBSERVED here and carries no criterion: its pass writes nothing for it, and the pass's acceptance
ledger copies its line. **Rows that stay to build: S3, S9's page half, S24 and S25.**

| Row | Id | Verdict | Evidence |
|---|---|---|---|
| S1 | 1 | held by unit 77 | `tools/memory-tree/adopt_program.py#FX_CI_TREE` plants the GitHub job `tag-run`, whose step is `- run: !!str \|2-` holding `npm publish`, and `tools/memory-tree/adopt_program.py#FX_CI_STATES` grades it `refused: npm publish` under `TOOL-dLinkedLibrary-77 AC1`. AC1 has no row. |
| S2 | 17 | held by the built reader | `tools/memory-tree/adopt_program.py#read_ci_jobs` splits the text after replacing each CRLF and strips each line's tail (`tools/memory-tree/adopt_program.py@f3b0dc2e3fbd:286`), before any header, extent or refusal test; §4's probe read a CRLF GitLab `script: \|` block and a CRLF GitHub continued `run: \|` block as `npm publish` each. The plant half is held by §8 F2. AC2 has no row. |
| S3 | 29 | stays | §4's probe read `- npm test` followed by a deeper `# note` as `unreadable multi-line scalar script`, and `grep -c 'unreadable multi-line scalar' help/adopt.md` prints 0; unit 78's §5 leaves the page sentence to this row. |
| S4 | 8 | held by unit 71 | `<<: *publish` reads `refused: opaque step << *publish`, the merge key first, graded as the `merged` job of `TOOL-dLinkedLibrary-71 AC1` in `tools/memory-tree/adopt_program.py#FX_CI_STATES`. |
| S5 | 42 | held by unit 76 | `tools/memory-tree/adopt_program.py#FX_CI_GITLAB_DEFAULTS` grades `<<: *publish` under `default:` as `opaque step << default:<<` (`TOOL-dLinkedLibrary-76 AC2`). AC5 has no row. |
| S6 | 19 | held by unit 76 | The same case reads the full string 76 S2 states. |
| S7 | 24 | held by the built reader | `tools/memory-tree/adopt_program.py#derive_ci_file_refusal` is the one function the `include:`, `extends:` and job-wide refusals call (`tools/memory-tree/adopt_program.py@f3b0dc2e3fbd:519-524`), the last carrying 76's `default:` hit and 84's job-wide hits; only the reason text is the caller's. AC6 has no row. |
| S8 | 37 | held by the built reader | Every file-wide hit pairs every job through `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, whose two-job trees units 83 and 84 already plant (`tools/memory-tree/adopt_program.py#FX_CI_PLAIN_JOBS`); §4's probe refused both jobs either side of 76's `default:` merge key and both jobs of one 79 stage. The plant half is held by §8 F2. AC7 has no row. |
| S9 | 5 | page half stays | §4's probe refused both jobs of each global `after_script:` tree; `after_script` reads through the branch 84 AC2's `before_script:` plant reds (`tools/memory-tree/adopt_program.py#GITLAB_DEFAULT_KEYS`), so the plant half is held by §8 F2. `help/adopt.md` names no global key, and unit 84's §5 leaves that sentence to this row. AC8 has no row. |
| S10 | 38 | goes with unit 75 | Unit 75 is WONTDO at its rev-3 (its §8 F2): its S2 resolution and rewrite never ran, and `git ls-files memory/map` lists no `.reuse.toml` part. AC10 has no row. |
| S11 | 21 | goes with unit 75 | No part is tracked to rewrite, and `tools/memory-tree/reuse_entries.py#check_reuse_entries` already compares each part's tag exactly with its stem. AC11 has no row. |
| S12 | 25 | goes with unit 75 | 75's `hyphen-tag` plant was never built: `git grep -n hyphen-tag -- tools` prints nothing, and 75's predicate prints nothing over `tools` and `memory/map`. AC12 has no row. |
| S13 | 7 | goes with unit 75 | No pass of 75 runs, so no pass-start population exists to record. AC13 has no row. |
| S14 | 2 | goes with 80's held S12 | Unit 80 rev-5 holds its S12 by unit 67, so no POSIX image arm was built: `tools/memory-tree/gotchas.py` holds no `/proc` read. AC14 has no row. |
| S15 | 16 | goes with 80's held S12 | The same. |
| S16 | 22 | goes with 80's held S12 | The same; AC15 has no row. |
| S17 | 40 | goes with 80's held S12 | The same: no case comment exists to cite `tools/unattended/lib-unattended.sh#read_pid_image`. |
| S18 | 3 | goes with 80's S23 | Unit 80 rev-5's S23 goes with unit 68, never built, so no guard is owed. AC16 has no row. |
| S19 | 4 | held by units 64 and 74 | Unit 74's acceptance ledger hands this row off: unit 64 rev-7 grades AC12's population over `-- tools skills`, so no amendment line is owed. Unit 64's ledger S6 line records that its pass landed no `resolve_bash` call; §4's `ast` count finds one product call, in `tools/memory-tree/gotchas.py#resolve_observed_argv`, the other being unit 67's self-test expectation in `tools/memory-tree/gotchas.py#cmd_selftest`. AC17 has no row. |
| S20 | 18 | goes with 80's AC1 | Unit 80 rev-5 holds its S1 by unit 64 and keeps no AC1, so the half S20 corrects has no criterion. AC18 has no row. |
| S21 | 6 | goes with 80's AC1 | The same. |
| S22 | 12 | goes with 80's AC22 | Unit 80 rev-5 holds its S28 and keeps no AC22. AC19 has no row. |
| S23 | 14 | goes with 80's S10 | Unit 80 rev-5's S10 goes with unit 74's held rows, so no floor is raised. AC20 has no row. |
| S24 | 15 | stays, re-cited | Unit 80 built its S11 over `*.py` hosts only, and the arm's comment says it does not check a Python block in a shell, Markdown or JavaScript host; §4's probe found Python-row blocks in hosts outside `*.py`. |
| S25 | 39 | stays, rewritten by §8 F3 | The same population; F3 reads each such block as its own host. |
| S26 | 26 | held by the lander | Unit 80 rev-5 holds its S9: `tools/govkit/govkit.py#cmd_mint` moves every carrier through `tools/govkit/govkit.py#write_version_carriers`, and §4's grep prints one roles marker, equal to `tools/roles/roles_lib.py#KIT_ROLES_VERSION`. AC22 has no row. |
| S27 | 27 | held by the lander | Unit 80 rev-5 holds its S4 the same way; one memory-tree marker prints, equal to the `KIT_MEMORY_TREE_VERSION` that `tools/memory-tree/check-memory-hygiene.sh` sets. AC23 has no row. |
| S28 | 10 | held by the lander | One codebase-map marker prints, equal to `tools/codebase-map/map_lib.py#KIT_CODEBASE_MAP_VERSION`, and 80 keeps no AC5 to widen. |
| S29 | 28 | goes with 80's AC24 | Unit 80 rev-5 holds its S30 by units 71 and 72 and keeps no AC24. AC24 has no row. |
| S30 | 41 | goes with 80's S4 | 80's S4 range is held by the lander, so no range is derived. AC25 has no row. |
| S31 | 23 | goes | Unit 75 runs no pass, and unit 80's §10 carries its own query since its rev-4, so no subject's recall is the census query left to re-run. AC26 has no row. |
| S32 | 11 | goes | The same; this spec's §10 names its own query. |

- **S3** — id 29, M15. The split-scalar test in `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested
  `derive_block_lines` reads the next line skipping comment-only lines as it already skips blank ones
  (`tools/memory-tree/adopt_program.py@f3b0dc2e3fbd:317`), so `- npm test` followed by a deeper `# note`
  reads `importable`, while unit 78's `split-item` still refuses. `help/adopt.md` gains one sentence after
  the census table naming the refusal `unreadable multi-line scalar <key>`, `<key>` the key the scalar
  sits under. Observed by AC3 and AC4.
- **S9** — id 5, M5, the page half. `help/adopt.md` gains one sentence after the census table: a
  top-level `before_script:` or `after_script:` joins every GitLab job's lines, as `default:`'s do, and a
  `!reference`, alias or merge key in a top-level `variables:`, `workflow:`, `image:`, `services:`,
  `cache:`, `before_script:` or `after_script:` refuses every job in the file as `refused: opaque step
  <key> <block>:<child>`. The plant half is NOT OBSERVED here: §8 F2 holds it. Observed by AC9.
- **S24** — id 15, M8. The free-name read unit 80 built
  (`tools/lib/resolve-python.test.sh@346ecd0e038d:699`) reads every host the parity loop lists for a row
  whose canonical is `*.py` (`tools/lib/resolve-python.test.sh@346ecd0e038d:672`), the hosts outside
  `*.py` included, where today it collects only `*.py` hosts (`:671` and `:678`). Observed by AC21.
- **S25** — id 39, M8. In a host outside `*.py` each block is read as its own host: a name it references
  at global scope that the block neither binds nor `builtins` holds is named with its row, file and
  block, as the arm names one today. The arm's comment states the new boundary: a block hosted outside
  `*.py` binds every name it reads itself, and the program around it is not read. Observed by AC21.

## 3. Non-goals (OUT)

- The HIGH findings of the same audit: units 81 to 85, one per id.
- Re-opening any unit's design: each row corrects the built code or a page, or records where the
  finding lands.
- A gate per left-shift the report proposes: every row lands on an existing reader, page or arm.
- Any row §2 names held or gone: its pass writes nothing for it, plants included (§8 F2).
- Slicing a host program around a block, a shell heredoc, a `-c` argument or a fenced block (§8 F3).

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-75` — S1's predicate, S2's rewrite, S3's plant and AC2's ledger, which S10 to S13 corrected, and §10's recall line, which S31 and S32 replaced; unit 75 is WONTDO at its rev-3, so those rows go (ids 38, 21, 25, 7, 23, 11)
- **consumes-from** `TOOL-dLinkedLibrary-76` — S2's reason and file-wide refusal and S4's plant trees, built, which hold S4 to S8 (ids 8, 42, 19, 24, 37)
- **consumes-from** `TOOL-dLinkedLibrary-77` — AC1's GitHub plant and the header reader, built, which hold S1 and S2 (ids 1, 17)
- **consumes-from** `TOOL-dLinkedLibrary-78` — S3's split-scalar refusal, which S3 corrects, and its §5 page note, which S3 answers (id 29); S2's continuation reads CRLF, so S2 is held (id 17)
- **consumes-from** `TOOL-dLinkedLibrary-79` — S4's plant trees, whose stage reading refuses every job of a stage, so S8 is held (id 37)
- **consumes-from** `TOOL-dLinkedLibrary-80` — S11's free-name read, built, which S24 and S25 widen; S1, S4, S9, S10, S12, S23, S28, S30 and their criteria, held or gone in 80, so S14 to S23 and S26 to S32 go or are held (ids 15, 39, 2, 16, 22, 40, 3, 4, 18, 6, 12, 14, 26, 27, 10, 28, 41, 23, 11)
- **consumes-from** `TOOL-dLinkedLibrary-84` — S3's global `after_script:` reading, built, which holds S9's plant half, and its §5 page note, which S9 answers (id 5)
- **consumes-from** `TOOL-dLinkedLibrary-85` — the third header form, built, which S1's `- run: !!str |2-` plant is graded against (id 1)
- **consumes-from** `TOOL-dLinkedLibrary-74` — AC12's population, which unit 64 rev-7 grades, so S19 is held (id 4)
- **consumes-from** `TOOL-dLinkedLibrary-64` — S6's `--observe` resolution, which landed no `resolve_bash` call, so S19 is held (id 4)
- **hands-off** `TOOL-dLinkedLibrary-90` — S2's per-line CR strip and AC2's CRLF plants, which unit 90 moves into one decoder that also drops a BOM, in every dialect; at rev-4 S2 carries no row, and the strip unit 90 absorbs is the built one in `tools/memory-tree/adopt_program.py#read_ci_jobs` (id 33)
- **hands-off** `TOOL-dLinkedLibrary-91` — S25 with AC21, which unit 91's S22 and S24 correct; at rev-4 S25 reads each block as its own host and slices no program (§8 F3), and S5, S7, S14 to S16, S20, S22, S27 and S28 with AC6, AC19, AC23 and AC26 carry no row (ids 23, 8, 9, 35, 15, 36, 13, 34, 18, 16, 26, 22, 37, 21, 17)

## 4. Design

### Evidence

Rev-4's probes ran on 2026-12-14 at `8b3b39a6c`, loading `tools/memory-tree/adopt_program.py` (blob
`f3b0dc2e3fbd`) by its path and calling `tools/memory-tree/adopt_program.py#read_ci_jobs` on literal texts:

- S1: a GitHub job whose step is `- run: !!str |2-` over `npm publish` read `npm publish`.
- S2: a CRLF `.gitlab-ci.yml` job with `script: |` over `npm publish`, and a CRLF GitHub job with a `run: |`
  block holding `npm \` then `publish`, each read `npm publish`.
- S3: a GitLab job `script:` holding `- npm test` then a deeper `# note` read `unreadable multi-line
  scalar script`; `grep -c 'unreadable multi-line scalar' help/adopt.md` printed 0.
- S4: a job `<<: *publish` read `opaque step << *publish`.
- S8: jobs `a` and `b` either side of `default:` holding `<<: *publish` both read `opaque step <<
  default:<<`; Azure jobs `one` and `two` of a stage whose `variables:` names `DEPLOY_TOKEN` both read
  `unreadable credentials deploy_token`.
- S9: jobs `a` and `b` either side of `after_script: [npm publish]` both read `npm publish`, and either
  side of `after_script: !reference [.cleanup, script]` both read `opaque step !reference after_script:`;
  `grep -n 'after_script' help/adopt.md` prints only the `default:` sentence of the census row.
- S19: an `ast` walk of `tools/memory-tree/gotchas.py` found `resolve_bash` called inside
  `tools/memory-tree/gotchas.py#resolve_observed_argv` and inside
  `tools/memory-tree/gotchas.py#cmd_selftest`, the latter unit 67's `observe-resolves` arm computing its
  expected head.
- S24, S25: the parity loop's grep over every row whose canonical is `*.py` listed hosts outside `*.py`
  holding 153 blocks of two rows, `resolve_kit_dir` and `resolve_prefix_token`, across 97 row-host pairs
  (all DERIVED, this revision's probe); a `symtable` read of each block alone, with only `builtins` bound,
  named no free name. `tools/check-wiring.sh` carries `resolve_kit_dir` inside a heredoc whose program
  is joined to a `-c` argument (`tools/check-wiring.sh@a369d9de31c1:531-573`), and the block imports
  `json` and `pathlib` in its own body (`:544`).
- S26 to S28: `git grep -h -o -E 'gov:kit roles@[0-9][0-9.]*[0-9]' -- tools help .claude` printed one
  distinct marker, and the same for `memory-tree` and `codebase-map` over the carriers 80's AC5 named,
  each equal to its constant.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S3, the reader and one `ci-census` plant job
- `help/adopt.md`: S3, S9
- `tools/lib/resolve-python.test.sh`: S24, S25
- this unit's acceptance ledger under `memory/builds/dLinkedLibrary/build/`: every row, the held lines
  included

### Alternatives rejected

- **One unit per finding.** The M4 section cited in §1 forbids it.
- **Folding each item into its unit's spec.** The owner's 2026-10-05 ruling promotes every minor and folds
  none.
- **S25 by slicing the host program.** §8 F3: no block outside `*.py` reads a name its program binds,
  and three container parsers would guard a case no host has.
- **Building the guard-only plants of S2, S8 and S9.** §8 F2: each adds an instance of a class an
  existing plant already reds through the same code.

## 5. Production-readiness checklist

- security — S3 stops a comment line refusing a job the census can read; it reads no new input.
- perf / scale — S24 adds one `symtable` read per Python block hosted outside `*.py` to the resolver
  suite.
- error / empty / loading states — the free-name read keeps its empty-population red over the widened
  population.
- observability — S25 names the row, file, block and name, as the built arm does.
- risks — S25 reds a future block hosted outside `*.py` that leans on its program's import; the fix is
  an import inside the block, as `resolve_kit_dir` already does.
- testing — AC3 by a direct call and a plant, AC4 and AC9 by grep against the pass-start page, AC21 by
  the arm run by hand and a scratch copy.
- migration — N/A: no row moves stored data.
- user docs — `help/adopt.md`, S3 and S9.

## 6. Acceptance criteria

- **AC3** — When `python -I -c` loads `tools/memory-tree/adopt_program.py` by its path and calls
  `read_ci_jobs` on a `.gitlab-ci.yml` job whose `script:` holds `- npm test` followed by a deeper `#
  note` line, the job reads `None`; on the `split-item` text of `FX_CI_TREE`, `- npm` continued by a
  deeper `publish`, it still reads `unreadable multi-line scalar script`.
  Red when: a comment-only line after an item refuses its job, or a split scalar stops refusing.
- **AC4** — When `grep -c 'unreadable multi-line scalar'` runs over `help/adopt.md` at this tip it prints
  1, and over the page at this pass's start, read with `git show`, it prints 0.
  Red when: the refusal ships with no sentence on the page.
- **AC9** — When `grep -n 'joins every GitLab job'` runs over `help/adopt.md` at this tip it prints S9's
  sentence naming `after_script:` and `workflow:`, and over the page at this pass's start it prints
  nothing.
  Red when: the global keys ship with no sentence on the page.
- **AC21** — When the free-name read is cut from the resolver suite (its path in Files touched) as this
  pass writes it and run by hand with `python -I` over every host the parity loop lists for a row whose canonical is
  `*.py`, it reads the blocks hosted outside `*.py` and names no free name; over a scratch copy of
  `tools/check-wiring.sh` under `%TEMP%/fn86` whose first `resolve_kit_dir` block lacks its `import
  json` line, it names `json`, the row `resolve_kit_dir` and the file.
  Red when: a Python block hosted outside `*.py` sits outside the read, or reads clean while it uses a
  name it never binds.
  figure: DERIVED at this pass, the count of blocks read outside `*.py`.

## 7. Gates

`adopt program selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `docs` · `help page commands` · `help reference pages` · `lexicon naming predicates` · `policy fixtures` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC3 · the `ci-census` plant's GitLab job whose `- npm test` item is followed by a deeper comment line, reading `importable`, the failing case staged by reading the comment line as a continuation · none
New arm: tools/lib/resolve-python.test.sh · covers AC21 · the free-name read over each Python block hosted outside `*.py`, the failing case staged by a scratch `resolve_kit_dir` block lacking its `import json` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — A row whose behaviour the built reader already gives, but whose plant no unit built: build the
  plant, or hold the row?** It governs S2's CRLF plants, S8's two-job trees and S9's global
  `after_script:` trees. Options: (a) hold each plant half and build none; (b) build each plant here. In
  each case §4's probe reads the behaviour the finding asks for, and an existing plant already reds the
  same code: unit 83's and 84's two-job trees pass through the one file-wide function, 84 AC2's
  `before_script:` tree passes through the branch `after_script` takes, and unit 90 moves the CR read
  into one decoder with plants of its own. So (b) adds an instance of a class already red, which unit 75
  §8 F2 (b) and unit 80 §8 F3 vetoed under the charter's yagni and class rules.
  RESOLVED (agent, 2026-12-14, delegated): (a), the one surviving option.
  options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — How does S25 read a Python block hosted outside `*.py`?** Options: (a) slice the host program
  around it, a shell heredoc's body, a `-c` argument or the runbook's fenced block, and read that program
  as the host, as rev-3 said; (b) read the block as its own host, `builtins` its only other binder;
  (c) hold S24 and S25, since no block there has a free name today. (c) leaves the class ungated as each
  new copy is inlined, which unit 80 §8 F3 and the charter's class rule veto. (a) builds three container
  parsers to find bindings no block uses: §4's probe read every block outside `*.py` alone and named no
  free name, and `tools/check-wiring.sh` joins its heredoc to a `-c` argument, so a slice of either is
  not the program; the charter's yagni rule vetoes it.
  RESOLVED (agent, 2026-12-14, delegated): (b), the one surviving option.
  options: (b) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 75 to 80, 22 MEDIUM and 10 LOW
  findings batched in one unit.
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 90 and 91, the mirrors of the consumes-from
  edges their specs declare, promoted from the spec audit of units 81 to 86; no scope or criterion moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `branch-guard self-test`, whose guard `tools/memory-tree/check-memory-hygiene.sh` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-14 · §1, §2 S1 to S32, §3 and its Edges, §4, §5, §6 AC1, AC2, AC5 to AC8, AC10 to
  AC20 and AC22 to AC26 dropped, AC3, AC4, AC9 and AC21 rewritten, §7, §8 F2 and F3 added and resolved,
  §10 · re-read at `8b3b39a6c` by the brief 2026-12-14-prompt-TOOL-dLinkedLibrary-86-rev4-brief. R1: unit
  75 is WONTDO at its rev-3, so S10 to S13, S31 and S32 go. R2: unit 80 closed at rev-5 building only
  S11, S19 and S20, so S14 to S23 and S26 to S32 go with a row 80 held or never built, or are held by
  the lander, and S24 and S25 stay, widening 80's built S11. R3: of the rows on units 64, 74, 76 to 79,
  84 and 85, S1, S2, S4 to S8 and S19 are held by the built tree, S3 stays with its defect present, and
  S9's page half stays (F2 holds its plant half). R4: the hands-off bullet to unit 90 no longer reads
  true, since S2 carries no row, and the one to unit 91 reads true only of S25 and AC21, whose slicing
  F3 replaces; both re-worded, so units 90 and 91's mirrors moved. The rev-3 leg `branch-guard
  self-test` goes with S27's carriers. Rows that stay to build: S3, S9's page half, S24 and S25,
  observed by AC3, AC4, AC9 and AC21; the unit does not retire.

## 10. Reuse audit

No reuse scout record names this unit, and the recall query below raised inside `tools/playbook/tag_index.py#load_extractors` at this revision's run, so the seams below are this revision's reading of the code, and
no existing seam fits beyond them: S3 edits the nested `derive_block_lines` of
`tools/memory-tree/adopt_program.py#read_ci_jobs` in place; S9 and S3 add sentences beside the census
table of `help/adopt.md`; S24 and S25 widen the free-name read unit 80 built in
`tools/lib/resolve-python.test.sh`, reusing its block extractor and its `symtable` walk. No row mints a
second implementation of any.

Recall terms used: `python tools/memory-recall/query.py "how is a python block copied into a shell host checked for names it never binds" --terms "free name symtable inline parity block host heredoc builtins resolve_kit_dir census comment continuation split scalar"`
