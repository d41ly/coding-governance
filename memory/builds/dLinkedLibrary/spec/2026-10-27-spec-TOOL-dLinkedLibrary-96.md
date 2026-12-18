# TOOL-dLinkedLibrary-96 — the spec audit of units 87 to 91: its medium and low findings, batched

**Status:** CLOSED · rev-4 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 37 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-96-deviation-961.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-96-deviation-961.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-96-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-96-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-96-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-96-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-96-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-96-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-96-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-96-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-96-rev4-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-96-rev4-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-92-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-95 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 87 to 91
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md`) confirmed
14 MEDIUM and 7 LOW findings (PINNED, that review record).
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it` promotes them
into one batch unit, and this is it; each finding is its own scope row below, by report id.

**One row stays to build at rev-4: S15.** Rev-4 re-read every row against the run head `47b60d6cb`,
where units 87, 88, 89, 90 and 91 are CLOSED, each at its own last revision, unit 92 is WONTDO and unit 93
is in its pass at rev-3. Twenty of the 21 rows carry no build (DERIVED, §2's table): the built tree holds the reading
they ask for, a closed sibling's revision moved their target, or their whole work was a line in a CLOSED
unit's ledger or a plant whose break no verdict shows.

S15 stays because `TOOL-dLinkedLibrary-89` S1 built a reading no case observes: a top-level `spec:` with
no `---` after it is a job-wide block, never a job. Every case of
`tools/memory-tree/adopt_program.py#FX_CI_HEADERS` writes a `---`, so the header's blanking keeps the
`spec:` key out of the rows whatever `tools/memory-tree/adopt_program.py#GITLAB_JOB_WIDE_KEYS` holds. The
pass adds one separator-less case to that constant.

## 2. Scope (IN)

Each row of rev-3, re-read at `47b60d6cb` by this revision's probes (§4 Evidence). S15 stays to build. Every
other row is NOT OBSERVED here and carries no criterion, and a pass writes nothing for it.

| Row | Verdict | Evidence |
|---|---|---|
| S1 | held by the built tree | The flow and empty tests run inside the scalar branch, ahead of its `expression` reading. |
| S2 | target moved by 88 rev-3 | 88 AC4's staged copy now reads `expression`, which 88's ledger records. |
| S3 | held, both halves | 87's ledger AC5 line holds 91 S2; 91's pass landed 91 S3's paragraph at `42e7eeb69`. |
| S4 | no subject | 91 rev-4 gives S17 and AC17 no row. |
| S5 | no subject | 90 rev-4 holds its S2 and builds no `ci_lines`. |
| S6 | no subject | 90 rev-4 gives AC4 no row, and no `ci_lines` is built. |
| S7 | held by the built tree | The BOM drop precedes the one split, and 90 AC1 reds a BOM hiding a file-wide key. |
| S8 | no consumer | The census reads no blob through `read_blobs_at`. |
| S9 | held by the built tree | `run_git` decodes with replacement, so a stray byte grades. |
| S10 | no subject | 91 rev-4 gives S29 and AC29 no row. |
| S11 | no subject | 91 rev-4 gives S22, S24 and AC22 no row. |
| S12 | held by the history | Only 89's pass added a function, and its build commit re-rendered the map. |
| S13 | no verdict to guard, §8 F3 | Every non-empty value opening neither `[` nor `{` reads `expression`, quoted or not. |
| S14 | held; no verdict to guard, §8 F3 | A commented separator matches, and no separator break moves a verdict. |
| S15 | **stays to build** | No case plants a separator-less `spec:`. |
| S16 | no subject | 91 rev-4 gives S29 and AC29 no row. |
| S17 | no subject | 91 rev-4 gives S29 and AC29 no row. |
| S18 | settled by the built order, §8 F3 | A job's opaque step comes before its `$[[`, in one chain. |
| S19 | no subject | 91 rev-4 gives S18 and AC18 no row. |
| S20 | no subject | 91 rev-4 gives S17 and AC17 no row. |
| S21 | settled by 89 S3 as built, §8 F3 | A `$[[` outside every job refuses every job with one reason. |

### Unit 88: the order of the flow test and the scalar branch

- **S1** — id 1, M1. Held. `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `read_ci_credential`
  returns nothing for a value of `[]` or `{}` (`tools/memory-tree/adopt_program.py@8f88bccd078c:400`), then
  reads a value opening `[` or `{` as `flow` and any other as `expression` in one expression
  (`tools/memory-tree/adopt_program.py@8f88bccd078c:403`). §4's probe read 88 AC1's tree `flow` for both
  jobs and `variables: {}` with no reason. NOT OBSERVED: 88's cases `TOOL-dLinkedLibrary-88 AC1` and
  `TOOL-dLinkedLibrary-88 AC5` observe it, and the order line in 88's ledger was a line in a CLOSED unit.
- **S2** — id 25, M1. Target moved. 88 rev-3 rewrote AC4: its staged copy, lacking the flow test, reads
  `expression`, and 88's ledger AC4 line records exactly that. The rev-3 claim this row corrected, that
  the copy reads `importable`, is no longer 88's. NOT OBSERVED: no criterion of 88 is left to restage.

### Units 87 and 88: where 91's Azure items land

- **S3** — id 2, M2. Held, both halves. 91 rev-4 marks its S2 held by 87's ledger AC5 line, which names
  81 S2's branches observed by 87 AC1 and AC2. 91 rev-4 moved its S3 to its own pass, which wrote the
  paragraph into `help/adopt.md` at `42e7eeb69`, the commit `git log -S 'unreadable variables item'` names.
  NOT OBSERVED: nothing lands at 87's or 88's pass, and both passes are done.

### Unit 91: the file-wide function's population

- **S4** — id 3, M3. No subject. 91 rev-4 gives S17 and AC17 no row, so no criterion counts the class
  this row stated. `tools/memory-tree/adopt_program.py#derive_ci_file_refusal` stays the one function
  every file-wide refusal calls. NOT OBSERVED: no population is left to print.

### Unit 90: one decode, every reader

- **S5** — id 4, M4. No subject. 90 rev-4 holds its S2: `tools/memory-tree/adopt_program.py#read_ci_jobs`
  splits a CI file's text once, before any dialect branch, and builds no `ci_lines`. NOT OBSERVED: there
  is no second path to name readers for.
- **S6** — id 18, M4. No subject. 90 rev-4 gives AC4 no row, and no `ci_lines` is built, so the decode walk
  has no boundary to walk to. NOT OBSERVED: §3's hands-off to units 97 and 100 states what moved.
- **S7** — id 28, M4. Held. `tools/memory-tree/adopt_program.py#read_ci_jobs` reads past one leading U+FEFF before
  its one split (`tools/memory-tree/adopt_program.py@8f88bccd078c:298`), and the `include:` test reads the
  split lines. §4's probe read S7's BOM-led CRLF tree's `test` and `lint` each
  `opaque step include remote.yml`. The case `TOOL-dLinkedLibrary-90 AC1` already reds a split that keeps
  the U+FEFF, through a top-level `before_script:` that reaches every job. NOT OBSERVED: an `include:` case
  would be a second instance of that class, and its staged red, a self-decoding reader, has no subject.
- **S8** — id 8, M5. No consumer. `tools/memory-tree/tree_lib.py#read_blobs_at` carries no `raw` keyword
  at the head, and no census reader calls it: `tools/memory-tree/adopt_program.py#read_blob` reads through
  `tools/memory-tree/adopt_program.py#run_git`. NOT OBSERVED: a keyword no caller passes is the charter's
  yagni case, and §3's hands-off to units 98, 100, 101 and 102 states what moved.
- **S9** — id 14, M5. Held. `tools/memory-tree/adopt_program.py#run_git` decodes git's output as UTF-8 with
  `errors="replace"` (`tools/memory-tree/adopt_program.py@8f88bccd078c:151`). §4's probe committed S9's
  `.gitlab-ci.yml` with the byte `FF` in a comment, read it through
  `tools/memory-tree/adopt_program.py#read_blob`, and both plain jobs read with no reason. NOT OBSERVED: no
  read returns None for that file, and the seam line in 90's ledger was a line in a CLOSED unit.

### Unit 91: the codebase-map criterion

- **S10** — id 9, M6. No subject: 91 rev-4 gives S29 and AC29 no row. NOT OBSERVED: no grep is left to
  compare with the constant.
- **S16** — id 6, L2. No subject, as S10. NOT OBSERVED: AC29's second half has no criterion to stage.
- **S17** — id 13, L3. No subject, as S10. NOT OBSERVED: no scratch clone of 91's is left to place.

### Unit 91: the runbook host

- **S11** — id 10, M7. No subject. 91 rev-4 gives S22, S24 and AC22 no row. The built free-name read in
  `tools/lib/resolve-python.test.sh` reads a host outside `*.py` block by block, each block its own host,
  by `TOOL-dLinkedLibrary-86` S24 and S25, and its comment states that a heredoc or a fenced block around a
  block is not read. NOT OBSERVED: no slicing read is left to correct.

### Units 87 to 90: the map freshness leg

- **S12** — id 11, M8. Held by the history. Of the build commits of units 87 to 91 that touch
  `tools/memory-tree/adopt_program.py`, only 89's, `6b04232d5`, adds a function, and it re-renders
  `memory/map/generated/` in the same commit (DERIVED, `git show` of each). NOT OBSERVED: the passes are
  done, and the ledger lines were lines in CLOSED units. S15 adds no function, so this unit's pass owes
  no re-render.

### Unit 87: the quoted scalar

- **S13** — id 24, M9. No verdict to guard. The built scalar branch reads every non-empty value opening
  neither `[` nor `{` as `expression`, quoted or not, and §4's probe read S13's quoted tree `expression`
  for both jobs. 87's own pass staged its scalar red as a copy lacking the branch, which its ledger AC4
  line records. NOT OBSERVED: §8 F3 gives the quoted plant no build.

### Unit 89: the header document and its interpolations

- **S14** — id 26, M10. Held, and no verdict to guard. The separator test
  (`tools/memory-tree/adopt_program.py@8f88bccd078c:455`) matches `---` followed by whitespace or the line's
  end, so `--- # end of header` is a separator. A `$[[` on any line outside every job refuses every job,
  header or none. §4's probe read both trees so. A scratch copy whose separator never matches, and one
  matching only a bare `---`, read every `FX_CI_HEADERS` case and S14's tree unchanged. NOT OBSERVED:
  §8 F3 gives the commented-separator plant no build.
- **S15** — id 5, L1. **Stays to build.** A case of
  `tools/memory-tree/adopt_program.py#FX_CI_HEADERS`, keyed `TOOL-dLinkedLibrary-96 AC15`: a top-level
  `spec:` block whose `inputs:` gives `stage` the default `test`, with no `---` after it, over the two
  plain jobs `release` running `./release.sh` and `test` running `npm test`, each reading `importable`. The
  plant writes it as a whole-file scratch tree and compares its rows with exactly those two, so a `spec` or
  `inputs` row reds it. The comment above the constant and the docstring of
  `tools/memory-tree/adopt_program.py#check_ci_census_plant` name the new case. Observed by AC15.
- **S18** — id 15, L4. Settled by the built order. 89's pass made the `$[[` test one more step of the one
  per-job chain, after its opaque steps
  (`tools/memory-tree/adopt_program.py@8f88bccd078c:525`), as the docstring of
  `tools/memory-tree/adopt_program.py#read_ci_jobs` states. §4's probe read S18's `release`
  `opaque step extends .base`, with its `extends:` line before the `$[[` and after it. NOT OBSERVED: the
  reason no longer depends on a builder's order, §8 F3 weighs the order the built chain chose, and the
  seam line in 89's ledger was a line in a CLOSED unit.
- **S20** — id 20, L6. No subject: 91 rev-4 gives S17 and AC17 no row, so no enumeration is left to list
  89 S3's call in. NOT OBSERVED: as S4.
- **S21** — id 27, L7. Settled by 89 S3 as built. 89 S3 refuses every job with the same reason when a `$[[`
  sits outside every job, and the file-wide reason returns before any job's own chain
  (`tools/memory-tree/adopt_program.py@8f88bccd078c:552`). §4's probe read S21's tree's `release` and
  `test` each `opaque step inputs cmd`; within a line the first `$[[` names `<name>`. NOT OBSERVED: the
  printed name no longer depends on a builder's order, and §8 F3 weighs the precedence.

### Unit 91: the ledger absence grep

- **S19** — id 19, L5. No subject: 91 rev-4 gives S18 and AC18 no row. NOT OBSERVED: no absence grep is
  left to scope.

## 3. Non-goals (OUT)

- The HIGH findings of the same audit: units 92 to 95, one per id.
- Re-opening any unit's design: S18's and S21's precedences stay as 89's pass built them (§8 F3).
- A plant for a reading the built tree holds and no probed break moves: S7, S13 and S14 (§8 F3).
- A gate per left-shift the report proposes, among them a spec-tokens refusal of `%[A-Z_]+%` in a
  criterion and a records check of landing rows.
- Lines in the acceptance ledgers of CLOSED units: no row of this unit writes one.
- The rescope of the rows other units hold against this unit: the main loop's `--rescope`.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-71` — S1's per-job test and S2's one file-wide function, `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, as built; at rev-4 S4, S18 and S20 carry no row, so this unit names neither as a seam another unit extends (ids 3, 15, 20)
- **consumes-from** `TOOL-dLinkedLibrary-87` — its ledger's AC5 line, which holds S3's ledger half; at rev-4 its pass wrote no line, plant or re-render for this unit, and S12 and S13 carry no row (ids 2, 11, 24)
- **consumes-from** `TOOL-dLinkedLibrary-88` — S1, S4 and AC4 as rev-3 built them, which hold S1 and move S2's target; at rev-4 its pass landed no page sentence and added no function (ids 1, 25, 2, 11)
- **consumes-from** `TOOL-dLinkedLibrary-89` — S1's separator-less `spec:` reading and S6's `FX_CI_HEADERS`, which S15 plants at this unit's pass; S14, S18, S20 and S21 carry no row, and S12 is held by 89's build commit (ids 5, 26, 15, 20, 27, 11)
- **consumes-from** `TOOL-dLinkedLibrary-90` — S1's BOM drop and S3's `FX_CI_BOM_TREES`, which hold S7; at rev-4 no `ci_lines` is built and S2 and AC4 carry no row, so S5, S6, S8 and S9 carry none (ids 4, 18, 28, 8, 14, 11)
- **consumes-from** `TOOL-dLinkedLibrary-91` — S3's paragraph, which its own pass landed, holding S3; at rev-4 S17, S18, S22, S24 and S29 with AC17, AC18, AC22 and AC29 carry no row, so S4, S10, S11, S16, S17 and S19 have no subject (ids 2, 3, 9, 10, 6, 13, 19)
- **consumes-from** `TOOL-dLinkedLibrary-93` — S2's call to `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`; at rev-4 S4 carries no row, so this unit lists no call site (id 21)
- **hands-off** `TOOL-dLinkedLibrary-97` — at rev-4 S6 and AC6 carry no row and no `ci_lines` is built, so no decode walk is left for unit 97's closed decode table and planted reds (id 9)
- **hands-off** `TOOL-dLinkedLibrary-98` — at rev-4 S8 and AC8 carry no row and `tools/memory-tree/tree_lib.py#read_blobs_at` gains no `raw` keyword, so unit 98's filter-free blob has no probe to observe (id 10)
- **hands-off** `TOOL-dLinkedLibrary-100` — at rev-4 S6, S8 and AC6 carry no row, so no walk or keyword is left for unit 100 to extend to imported helpers (id 27)
- **hands-off** `TOOL-dLinkedLibrary-101` — at rev-4 S8 and AC8 carry no row, so AC8's red clause has no break for unit 101 to stage (id 29)
- **hands-off** `TOOL-dLinkedLibrary-102` — at rev-4 S4, S8 and S20 with AC4, AC8 and AC20 carry no row and §4 mints no identifier, so unit 102's rows that restate them, land at this unit's pass or correct §4's cites and Inventory have no subject (ids 2, 31, 15, 6, 7, 8, 20)

## 4. Design

### Where each item lands

| Lands at the pass of | Items |
|---|---|
| this unit (order 37) | S15, observed by AC15 |

Every other row carries no row (§2). `doc.build-method#m6-passes-commits-parallelism` sequences the passes;
S15 writes `tools/memory-tree/adopt_program.py` after unit 93's pass, which writes the same file, and
neither reads the other's case.

### Evidence

Each probe ran on 2026-12-14 at `47b60d6cb`, by `python -I` over a scratch script that loaded
`tools/memory-tree/adopt_program.py` by its path and passed each tree to
`tools/memory-tree/adopt_program.py#read_ci_jobs`, unless the line says otherwise (each DERIVED, this
revision's probe).

| Tree or copy | Read at the head |
|---|---|
| 88 AC1's `variables: [ { group: release-vars } ]` over `FX_CI_AZURE_PLAIN_JOBS` | both jobs `unreadable variables item flow` |
| `variables: {}` over the same jobs | both jobs no reason |
| S13's `variables: '${{ parameters.vars }}'` beside a `parameters:` list | both jobs `unreadable variables item expression` |
| S14's header, `--- # end of header`, `DEPLOY_CMD: $[[ inputs.cmd ]]` | both jobs `opaque step inputs cmd` |
| the same `variables:` and jobs with no header | both jobs `opaque step inputs cmd` |
| S15's separator-less `spec:` over `release` and `test` | rows `release` and `test` alone, no reason |
| S15's tree, a copy with `spec` out of `GITLAB_JOB_WIDE_KEYS` | rows `spec`, `release` and `test`, no reason |
| every `FX_CI_HEADERS` case, the same copy | each case held |
| every `FX_CI_HEADERS` case and S14's tree, a copy whose separator never matches | each held, S14's unchanged |
| the same, a copy whose separator is a bare `---` only | each held, S14's unchanged |
| S18's `release`, `extends: .base` before the `$[[` line, and after it | `opaque step extends .base` both ways |
| S21's tree | `release` and `test` each `opaque step inputs cmd` |
| S7's BOM-led CRLF `include: remote.yml` over `test` and `lint` | both `opaque step include remote.yml` |
| S9's `FF` comment, committed with `core.autocrlf` false, read by `read_blob` | the byte as U+FFFD, both jobs no reason |

- The S15 copy is the red of AC15's failing case: no existing case sees it, and the separator-less tree
  does, as a `spec` row graded with no reason.
- `git log --format=%h --grep='TOOL-dLinkedLibrary-<n>)' -- tools/memory-tree/adopt_program.py` for each
  of units 87 to 91 names one build commit each; `git show` counts added `def` lines as 0, 0, 1, 0 and 0,
  and only 89's `6b04232d5` touches `memory/map/generated/` (DERIVED, this revision's probe).
- `grep -n 'TOOL-dLinkedLibrary-96'` over the acceptance ledgers of units 71, 81 and 86 to 91 prints
  nothing (DERIVED): no pass wrote a line for this unit.
- `git grep -n 'read_blobs_at' -- tools/memory-tree/adopt_program.py` prints nothing (DERIVED), and
  `tools/memory-tree/tree_lib.py#read_blobs_at` takes `root` and `requests` alone.

### Inventory

No identifier is minted. The case key `TOOL-dLinkedLibrary-96 AC15` is a new entry of an existing constant.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S15's case, the constant's comment and the plant's docstring

### Alternatives rejected

- **One unit per finding.** The M4 section cited in §1 forbids it.
- **Folding each item into its unit's spec.** The owner's 2026-10-05 ruling promotes every minor and
  folds none.
- **S15 as an in-process check beside `FX_CI_DEFAULT`.** The whole-file tree through `adopt census` is
  where 89's cases already read their rows exactly, so a stray `spec` row reds it there.
- **Retiring the unit with S15.** §8 F3 weighs it.

## 5. Production-readiness checklist

- security — N/A: a fixture case, no read path or write path moves.
- perf / scale — one more scratch tree in the `ci-census` plant, as each `FX_CI_HEADERS` case adds.
- error / empty / loading states — N/A: the case grades two plain jobs `importable`.
- observability — the plant prints the case by its key, held or missed.
- risks — none beyond a fixture case; §7 states what the arm does not check.
- testing — AC15, by the plant and a staged copy.
- migration — N/A: no data moves.
- user docs — none under `help/`: the census's reading does not move.

## 6. Acceptance criteria

Every other criterion of rev-3 carries no row at rev-4; §2 names why for each row.

- **AC15** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs at the pass
  tip, it prints `TOOL-dLinkedLibrary-96 AC15 · held`: the separator-less tree's `adopt census` rows are
  `release` and `test` alone, each `importable`, and no row is named `spec` or `inputs`. When `python -I`
  loads a scratch copy of `tools/memory-tree/adopt_program.py` whose `GITLAB_JOB_WIDE_KEYS` lacks `spec`
  and reads the case's tree through `read_ci_jobs`, it prints a row `spec`, and every `FX_CI_HEADERS` case
  of 89 still reads its own rows.
  Red when: a separator-less `spec:` is graded as a job.

## 7. Gates

`adopt program selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC15 · the `ci-census` plant's separator-less header tree, the failing case staged by `spec` left out of `GITLAB_JOB_WIDE_KEYS` · none

What the arm does not check: the header's separator. §4's probe shows no separator break moves any case's
rows, because `spec` among the job-wide keys keeps the header out of them; nor a header holding an opaque
key or a `$[[`, which no case plants.

## 8. Open questions


- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of a repaired unit's clause. (b) splits clauses the
  repaired units carry whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3,
  the precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Which reason wins when one job holds a 71 S1 token and a `$[[`?** Options: (a) the first in the
  job's line order; (b) 71 S1's keys always; (c) `$[[` always. (a) is the rule the report's corrected
  fix for id 27 states for two `$[[` hits, so one rule covers both; (b) and (c) each add a precedence no
  spec states. RESOLVED (agent, 2026-10-27, delegated): (a), S18. widens: none · relaxes: none
- **F3 — Which rows earn a build at `47b60d6cb`?** Options: (a) S15 alone; (b) none, and the unit retires
  `WONTDO`; (c) S15 with the plants of S7, S13 and S14, and S18 and S21 rebuilt to F2's line order and an
  own-line hit first. (c)'s plants guard no verdict a probed break moves, S14's, or a narrowing no reader
  asks for, S7's and S13's, so the charter's yagni rule vetoes them. Its rebuilds re-open 89's design,
  which §3 excludes: the built chain reads a job's opaque steps before its `$[[`, as F2's option (b), and
  89 S3 gives every job one reason for a `$[[` outside every job. The question F2 and S21 answered, a
  reason depending on a builder's order, is settled by that one built order. (b) leaves 89 S1's
  separator-less reading with no case that reds it, and §4's probe shows a copy without it grades a
  `spec` row; the charter's gate rule vetoes that. The rows other units hold against this unit's dropped
  rows are the main loop's to rescope. RESOLVED (agent, 2026-12-14, delegated): (a), the one surviving
  option. options: (a) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none


## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 87 to 91, 14 MEDIUM and 7 LOW
  findings batched in one unit.
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 97, 98, 100, 101 and 102, the mirrors of the
  consumes-from edges their specs declare, promoted from the spec audit of units 92 to 96;
  no scope or criterion moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `codebase-map gate coverage`, `codebase-map kit selftest`, `drift-audit selftest` and `scratch-guard self-test`, whose guard `tools/memory-tree/tree_lib.py` trips, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-14-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows none.

- rev-4 · 2026-12-14 · §1, §2 S1 to S21 and its row table, §3 and its Edges, §4, §5, §6 AC1 to AC14 and
  AC16 to AC21 given no row and AC15 rewritten, §7, §8 F3 added and resolved, §10 · re-read at
  `47b60d6cb` by the brief 2026-12-14-prompt-TOOL-dLinkedLibrary-96-rev4-brief, items R1 to R3. R1: units
  87 to 91 are CLOSED and no pass wrote a line for this unit; S1, S3, S7, S9, S12 and S14 are held by the
  built tree or its history, S2's target moved with 88 rev-3, S13 and S14 guard no verdict, and S18 and
  S21 are settled by 89's built order (F3). R2: unit 92's retirement touches no row; unit 93 rev-3 names
  no `ci_lines`, and unit 91 rev-4's dropped AC17, AC18 and AC29 and S17, S22, S24 and S29 leave S4,
  S10, S11, S16, S17, S19 and S20 with no subject; every consumes-from edge is re-worded. R3: the
  hands-off edges to units 97, 98, 100, 101 and 102 no longer read true, since S6, S8, AC4, AC6, AC8 and
  AC20 carry no row. Mirrors moved: the consumes-from edges and rows of units 97, 98, 100, 101 and 102,
  and the hands-off edges of units 71, 87, 88 and 89. Rows that stay to build: S15, observed by AC15; the
  unit does not retire.

## 10. Reuse audit

S15 extends `tools/memory-tree/adopt_program.py#FX_CI_HEADERS`, the constant whose cases
`tools/memory-tree/adopt_program.py#check_ci_census_plant` writes as whole-file trees and compares row
for row; no existing seam fits beyond it. `git grep -n 'spec:\\n' -- tools/memory-tree/adopt_program.py`
finds the header document only in that constant's three cases (DERIVED, this revision's probe), and no
other plant constant reads a GitLab header. No reuse scout record of this build names this unit, and
`tools/codebase-map/reuse_lookup.py` is not in the tree at the head.

Recall terms used: `python tools/memory-recall/query.py "how does the census keep a gitlab spec header out of its job rows" --terms "census spec header gitlab job-wide keys separator FX_CI_HEADERS plant whole-file tree"`, which raised in `tools/playbook/tag_index.py#derive_context` at the head and returned no ranking.
